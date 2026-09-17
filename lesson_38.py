from Camera import *
from objects.Rectangle import Rectangle
from objects.Objects import Circle, FPSDisplay, Text
from objects.Canvas import Canvas
import mediapipe as mp
from fusion_hat.tts import Piper
from fusion_hat.stt import STT
import threading
import quit
from queue import Queue
import cv2
import time

width = 1280
height = 720

camera = Camera(1, [
    Canvas('Lesson 38', 1280, 720, [FPSDisplay()])
])
camera.joystick.servos.set(-20, -20)
tts = Piper()
tts.set_model('en_US-ryan-high')
stt = STT('en-us')
faceFinder = mp.solutions.face_detection.FaceDetection(
    model_selection = 0,
    min_detection_confidence = .8
)
script = Queue()
running = True
lastAnnounce = False
blind = False
timeWithoutDetection = 0

def speak():
    while running:
        if not script.empty():
            command = script.get()
            tts.say(command)
        time.sleep(.01)

def listen():
    global running, camera, blind
    while running:
        command = stt.listen()
        if command in quit.commands:
            tts.say('Eat a butt')
            camera.joystick.servos.reset()
            running = False
        if command == 'track':
            camera.joystick.servos.tracking = True
        if command == 'release':
            camera.joystick.servos.tracking = False
        if command == 'blind' or command == 'bind':
            blind = True
        if command == 'restore':
            blind = False
def run(camera):
    global timeWithoutDetection, lastAnnounce
    camera.canvases[0].frame = camera.cam.capture_array()

    frame = cv2.cvtColor(camera.canvases[0].frame, cv2.COLOR_BGR2RGB)

    results = faceFinder.process(frame)
    if results.detections:
        if not lastAnnounce or (lastAnnounce and timeWithoutDetection > 100):
            script.put('Human target acquired.')
            timeWithoutDetection = 0
            lastAnnounce = True
        for detection in results.detections:
            # drawer.draw_detection(camera.canvases[0].frame, detection)
            bounding_box = detection.location_data.relative_bounding_box
            camera.canvases[0].vectors.append(
                Rectangle({
                    'upperLeft': (int(bounding_box.xmin * width), int(bounding_box.ymin * height)),
                    'lowerRight': (int((bounding_box.xmin * width)+ ((bounding_box.width * width ) - 1)), int((bounding_box.ymin * height) + ((bounding_box.height * height) - 1)))
                })
            )
            if blind:
                # relative_keypoints:
                # 0-1: Right(0) and left(1) eye
                # 2: Nose
                # 3: Mouth
                # 4-5: Right(4) and left(5) ear
                for eyeball in detection.location_data.relative_keypoints[0:2]:
                    camera.canvases[0].vectors.append(
                        Circle({
                            'center': (int(eyeball.x * width), int(eyeball.y * height)),
                            'color': (0, 0, 0),
                            'radius': 25,
                            'thickness': -1
                        })
                    )
        if camera.joystick.servos.tracking:
            box = results.detections[0].location_data.relative_bounding_box
            face_center = {
                'x': (box.xmin * width) + int((box.width * width) / 2),
                'y': (box.ymin * height) + int((box.height * height) / 2)
            }
            if face_center['x'] < width - 1 and face_center['y'] < height - 1:
                difference = {
                    'x': face_center['x'] - int((camera.canvases[0].width - 1) / 2),
                    'y': face_center['y'] - int((camera.canvases[0].height - 1) / 2) 
                }
                # Proportional tracking:
                panAngle = int(camera.joystick.servos.panAngle - difference['x'] / 50 / 3)
                tiltAngle = int(camera.joystick.servos.tiltAngle + difference['y'] / 50 / 3)

                camera.joystick.servos.set(panAngle, tiltAngle)
    else:
        if timeWithoutDetection > 200:
            script.put('No human target found. Continuing to scan')
            timeWithoutDetection = 0
            lastAnnounce = False
        else:
            timeWithoutDetection += 1
    camera.canvases[0].show(frames_count=camera.frames_count)

try:
    threading.Thread(target=speak, daemon=True).start()
    threading.Thread(target=listen, daemon=True).start()
    script.put('Operation destroy humans has been initialized')
    camera.joystick.servos.tracking = False
    while running:
        camera.run(run)
except CameraTerminated:
    camera.joystick.servos.reset()