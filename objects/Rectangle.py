from Drawable import DrawableObject
import cv2

class Rectangle(DrawableObject):
    def draw(self, frame, config, canvas):
        config = self.defaults(canvas) | config | self.overrides

        if config['bounce']:
            config = config | self.next_frame
            self.bounce(canvas, config)
        cv2.rectangle(frame, config['upperLeft'], config['lowerRight'], config['color'], config['thickness'])

    def bounce(self, canvas, config):
        if not self.animating:
            self.next_frame['upperLeft'] = (0, 0)
            self.next_frame['lowerRight'] = (int(canvas.width * .3), int(canvas.height * .5))
            self.animating = True

        config = self.defaults(canvas) | self.next_frame
        
        if self._beyond_y_border(canvas): # Redirect once object hits the bottom window
            self.next_frame['direction']['y'] = False
        if self._beneath_y_border(canvas): # Redirect once object hits the top of window
            self.next_frame['direction']['y'] = True
        if self._beneath_x_border(canvas): # Redirect once object hits left of window
            self.next_frame['direction']['x'] = True 
        if self._beyond_x_border(canvas): # Redirect once object hits right of window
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

    def _down_right(self):
        return self.next_frame['direction']['x'] and self.next_frame['direction']['y']

    def _up_right(self):
        return self.next_frame['direction']['x'] and not self.next_frame['direction']['y']

    def _down_left(self):
        return not self.next_frame['direction']['x'] and self.next_frame['direction']['y']

    def _up_left(self):
        return not self.next_frame['direction']['x'] and not self.next_frame['direction']['y']

    def _beyond_y_border(self, canvas):
        return self.next_frame['lowerRight'][1] >= canvas.height - 1

    def _beneath_y_border(self, canvas):
        return self.next_frame['upperLeft'][1] <= 0

    def _beyond_x_border(self, canvas):
        return self.next_frame['lowerRight'][0] >= canvas.width - 1

    def _beneath_x_border(self, canvas):
        return self.next_frame['upperLeft'][0] <= 0
