from Camera import *
from objects.Canvas import *
from objects.Objects import FPSDisplay
from fusion_hat.stt import STT
import threading
from queue import Queue
from picamera2 import Picamera2
import quit
import cv2
# To find usb connected devices:
# v4l2-ctl --list-devices

stt = STT('en-us')
running = True
commands = Queue()

def listen():
    global running
    while running:
        command = stt.listen(stream=False)
        if command in quit.commands:
            running = False
        commands.put(command)

camera = Camera(camera=1, canvases=[
    Canvas('Main', 1280, 720, [FPSDisplay()], coordinates=[100, 100]),
    Canvas('Primary', int(1280 / 4), int(720 / 4), coordinates=(100, 720 + 126)),
    Canvas('Secondary', int (1280 / 4), int(720 / 4), coordinates=(100 + int(1280 / 4), 720 + 126)),
    Canvas('Tertiary', int(1280 / 4), int(720 / 4), coordinates=(100 + int(1280 / 4) * 2, 720 + 126))
])

two = Picamera2(0)
two.preview_configuration.main.size = (1280, 720)
two.preview_configuration.main.format = "RGB888"
two.start()
usbCamera = cv2.VideoCapture(16)
usbCamera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
usbCamera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
usbCamera.set(cv2.CAP_PROP_FPS, 30)
main_camera = 'one'
cams = {
    'one': {
        'canvas': 1,
        'frame': camera.cam.capture_array()
    },
    'two': {
        'canvas': 2,
        'frame': two.capture_array()
    },
    'three': {
        'canvas': 3,
        'frame': usbCamera.read()[1]
    }
}

def run(camera):
    global main_camera, cams
    if not commands.empty():
        command = commands.get()
        if command in cams.keys():
            main_camera = command
    cams['one']['frame'] = camera.cam.capture_array()
    cams['two']['frame'] = two.capture_array()
    _, cams['three']['frame'] = usbCamera.read()
    
    list(map(lambda cam: camera.canvases[cam['canvas']].show(frame=cam['frame'], frames_count=camera.frames_count), cams.values()))
    camera.canvases[0].frame = cams[main_camera]['frame']
    camera.canvases[0].show(frames_count=camera.frames_count)

try:
    threading.Thread(target=listen, daemon=True).start()
    camera.joystick.servos.set(-20, -20)
    while running:
        camera.run(run)
except CameraTerminated:
    running = False
    camera.joystick.servos.reset()
