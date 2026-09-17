import cv2
from picamera2 import Picamera2
import string
import time

class CameraTerminated(Exception):
    def __init__(self):
        super().__init__('Camera Terminated')

class Camera():
    def __init__(self, name = 'Video', size = [1280, 720], coordinates = [100, 100]):
        self.name = name
        self.coordinates = coordinates

        self.cam = Picamera2()
        self.width = size[0]
        self.height = size[1]
    
        self.cam.preview_configuration.main.size = ( size[0], size[1] )
        self.cam.preview_configuration.controls.FrameRate = 60
        self.cam.preview_configuration.main.format = "RGB888"
        self.cam.preview_configuration.align()
        self.cam.configure("preview")

        self.frame = None

        self.next_frame = {
            'upperLeft': (int((self.width - 1) * .3), int((self.height - 1) * .3)),
            'lowerRight': (int((self.width - 1) * .5), int((self.height - 1) * .5)),
            'direction': {
                'x': True,
                'y': True
            }
        }

        self.start_time = time.perf_counter()

        # Default configurations for various shapes/objects drawn on the frame
        self.defaults = {
            'upperLeft': (int((self.width - 1) * .1), int((self.height - 1) * .1)),
            'lowerRight': (int((self.width - 1) * .9), int((self.height - 1) * .9)),
            'start': (50, 50),
            'end': (int(self.width - 50), int(self.height - 50)),
            'center': (int((self.width - 1) / 2), int((self.height - 1) / 2)),
            'radius': int((self.height - 1) * .1),
            'color': (0, 255, 0), # Green (Bl, Gr, Re)
            'thickness': int(self.width / 250),
            'textStart': (int(self.width * .01), int(self.height * .05)),
            'fontFace': cv2.FONT_HERSHEY_SIMPLEX,
            'fontThickness': int(self.width / 450),
            'fontScale': self.height * .0015,
            'frames': 30,
            'speed': 4,
            'animate': False
        }

    def start(self):
        self.cam.start()

    def run(self, flip = False, options = {}):
        start_time = self.start_time
        while True:
            delta = time.perf_counter() - start_time
            start_time = time.perf_counter()    
            
            self.defaults['frames'] = (self.defaults['frames'] * .90) + ((1 / delta) * .10)

            self.frame = self.cam.capture_array()   
            if flip:
                self.frame = cv2.flip(self.frame, -1) # Flips frame
            for method, arguments in options.items():
                getattr(self, method.strip(string.digits))(arguments)

            cv2.imshow(self.name, self.frame)
            cv2.moveWindow(self.name, self.coordinates[0], self.coordinates[1])
            if cv2.waitKey(1) == ord('q'):
                self.stop()

 
    def rectangle(self, config = {}):
        config = self.defaults | config 
        if config['animate']:
            config = config | self.next_frame
            self.dvd_menu_bonuce(config)    
        cv2.rectangle(self.frame, config['upperLeft'], config['lowerRight'], config['color'], config['thickness'])

    def dvd_menu(self, config = {}):
        config = self.defaults | config | { 'animate': True } 

        self.rectangle(config)

    def dvd_menu_bonuce(self, config):
        if self._beyond_y_border(): # Redirect once object hits the bottom window
            self.next_frame['direction']['y'] = False
        if self._beneath_y_border(): # Redirect once object hits the top of window
            self.next_frame['direction']['y'] = True
        if self._beneath_x_border(): # Redirect once object hits left of window
            self.next_frame['direction']['x'] = True 
        if self._beyond_x_border(): # Redirect once object hits right of window
            self.next_frame['direction']['x'] = False 
        
        if self._down_right():
            # Move rectangle down two pixels and right one pixel
            next_frame = { 
                'upperLeft': (config['upperLeft'][0] + int(config['speed'] / 2), config['upperLeft'][1] + config['speed']), 
                'lowerRight': (config['lowerRight'][0] + int(config['speed'] / 2), config['lowerRight'][1] + config['speed'])
            }
        if self._up_right():
            # Move rectangle up two pixels and right one pixel
            next_frame = { 
                'upperLeft': (config['upperLeft'][0] + int(config['speed'] / 2), config['upperLeft'][1] - config['speed']), 
                'lowerRight': (config['lowerRight'][0] + int(config['speed'] / 2), config['lowerRight'][1] - config['speed']),
            }
        if self._down_left():
            # Move rectangle down two pixels and left one pixel
            next_frame = { 
                'upperLeft': (config['upperLeft'][0] - int(config['speed'] / 2), config['upperLeft'][1] + config['speed']), 
                'lowerRight': (config['lowerRight'][0] - int(config['speed'] / 2), config['lowerRight'][1] + config['speed']),
            }   
        if self._up_left():
            # Move rectangle up two pixels and left one pixel
            next_frame = { 
                'upperLeft': (config['upperLeft'][0] - int(config['speed'] / 2), config['upperLeft'][1] - config['speed']), 
                'lowerRight': (config['lowerRight'][0] - int(config['speed'] / 2), config['lowerRight'][1] - config['speed']),
            }
        self.next_frame = self.next_frame | next_frame  

    def arrowedLine(self, config):
        self.line(arrow=True, config=config)

    def line(self, config = {}, arrow = False):
        config = self.defaults | config
        method = 'arrowedLine' if arrow else 'line'
        getattr(cv2, method)(self.frame, config['start'], config['end'], config['color'], config['thickness'])

    def circle(self, config = {}):
        config = self.defaults | config
        cv2.circle(self.frame, config['center'], config['radius'], config['color'], config['thickness'])        

    def draw(self, object, config = {}):
        config = self.defaults | config

        getattr(object, 'draw')(self.frame, config)

    def text(self, config = {}):
        config = self.defaults | config
        cv2.putText(self.frame, config['text'], config['textStart'], config['fontFace'], config['fontScale'], config['color'], config['fontThickness'])

    def fps(self, config = {}):
        config = self.defaults | config
        config['text'] = str(round(self.defaults['frames'], 1)) + ' fps'
        self.text(config)
 
    def _down_right(self):
        return self.next_frame['direction']['x'] and self.next_frame['direction']['y']

    def _up_right(self):
        return self.next_frame['direction']['x'] and not self.next_frame['direction']['y']

    def _down_left(self):
        return not self.next_frame['direction']['x'] and self.next_frame['direction']['y']

    def _up_left(self):
        return not self.next_frame['direction']['x'] and not self.next_frame['direction']['y']

    def _beyond_y_border(self):
        return self.next_frame['lowerRight'][1] >= self.height - 1

    def _beneath_y_border(self):
        return self.next_frame['upperLeft'][1] <= 0

    def _beyond_x_border(self):
        return self.next_frame['lowerRight'][0] >= self.width - 1

    def _beneath_x_border(self):
        return self.next_frame['upperLeft'][0] <= 0
    
    def stop(self):
        cv2.destroyAllWindows()
        print(f"{self.name} terminated.")
        raise CameraTerminated

