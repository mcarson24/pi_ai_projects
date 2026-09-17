import cv2
from picamera2 import Picamera2
import time
from joystick import Joystick
from objects.Canvas import Canvas
from objects.Objects import FPSDisplay
from collections.abc import Callable
from fusion_hat.pin import Pin, Mode, Pull

class CameraTerminated(Exception):
    def __init__(self):
        super().__init__('Camera Terminated')

class Camera():
    def __init__(self, camera = 0, canvases = []):
        self.canvases = [Canvas('Default', 1280, 720, [FPSDisplay()])] if len(canvases) == 0 else canvases
        self.cam = Picamera2(camera)
        self.joystick = Joystick('A1', 'A0', 4)
        self.start_time = time.perf_counter()
        self.size = {
            'width': self.canvases[0].width, 
            'height': self.canvases[0].height 
        } if type(self.canvases) is list else (canvases.width, canvases.height)
        
        self.cam.preview_configuration.main.size = (self.size['width'], self.size['height'])
        self.cam.preview_configuration.controls.FrameRate = 60
        self.cam.preview_configuration.main.format = "RGB888"
        self.cam.preview_configuration.align()
        self.cam.configure("preview")
        self.cam.start()
        self.user_context = {
            'start': [self.size['width'], self.size['height']],
            'end': [self.size['width'], self.size['height']],
            'clicked': False,
            'current_event': 0
        }
        self.button = Pin(22, mode=Mode.IN, pull=Pull.DOWN)

        for canvas in self.canvases:
            cv2.namedWindow(canvas.name, cv2.WINDOW_GUI_NORMAL)
            cv2.resizeWindow(canvas.name, canvas.width, canvas.height)
            cv2.moveWindow(canvas.name, canvas.coordinates[0], canvas.coordinates[1])
            cv2.setMouseCallback(canvas.name, self._mouseAction)
            canvas.frame = self.cam.capture_array()

        self.frames_count_timer_start = time.perf_counter()
        self.frames_count = 30.0
        self.mouseCallback = lambda self, event, x, y, flagg, params: None

    def run(self, _callback: Callable[[], None]=False, flip: bool=False) -> None:
        delta = time.perf_counter() - self.start_time
        self.start_time = time.perf_counter()    
        self.frames_count = (self.frames_count * .90) + ((1 / delta) * .10) # low pass filter

        if flip:
            self.frame = cv2.flip(self.frame, -1) # Flips frame

        if _callback:
            _callback(self)
        else:
            self.canvases[0].frame = self.cam.capture_array()
            self.canvases[0].show(frames_count=self.frames_count)
        if cv2.waitKey(1) == ord('q'):
            self.stop()

        self.joystick.run()

        return self
    def stop(self):
        cv2.destroyAllWindows()
        print(f"Canvases terminated.")
        raise CameraTerminated

    def mouse(self, _callback):
        self.mouseCallback = _callback

    def _mouseAction(self, event, x, y, flags, params):
        self.mouseCallback(self, event, x, y, flags, params)