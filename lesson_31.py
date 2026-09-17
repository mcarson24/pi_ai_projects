import cv2
import time
import threading
from Camera import *
from queue import Queue
from fusion_hat.stt import STT
from fusion_hat.tts import Piper
from objects.Canvas import Canvas
from objects.Rectangle import Rectangle
from fusion_hat.pin import Pin, Mode, Pull
from objects.Objects import FPSDisplay, Circle

COLORS = {
    'green': (0, 255, 0),
    'red': (0, 0, 255)
}
quit_commands = ['off', 'quit', 'leave', 'bye', 'goodbye', 'exit', 'terminate', 'kill', 'end']
initialWidth = 1280
initialHeight = 720
button = Pin(22, mode=Mode.IN, pull=Pull.DOWN)
camera = Camera(1, [
    Canvas('Lesson 31', initialWidth, initialHeight, [
        FPSDisplay(),
        Circle({
            'center': (int(initialWidth * .92), int(initialHeight * .05)),
            'radius': 28,
            'color': COLORS['green'],
            'thickness': -1
        }),
        Circle({
            'center': (int(initialWidth * .97), int(initialHeight * .05)),
            'radius': 28,
            'color': COLORS['red'],
            'thickness': -1
        })
    ], coordinates=[2560 - initialWidth - 100, 1440 - initialHeight - 100])
])
tts = Piper(model='en_US-lessac-low')
stt = STT('en-us')
running = True
previousMessage = ''
toSpeak = Queue()
commands = Queue()
timeWithoutFace = 0
faceFinder = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eyeFinder = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

def speak():
    while running:
        if not toSpeak.empty():
            tts.say(toSpeak.get())
        time.sleep(.1)

def listen():
    global running
    while running:
        command = stt.listen(stream=False)
        if command in quit_commands: 
            running = False
        else:
            commands.put(command)

def mouse(camera, event, x, y, flags, params):
    frame = camera.canvases[0].frame
    color = (frame[y,x][0], frame[y,x][1], frame[y,x][2])
    
    if event == cv2.EVENT_LBUTTONDOWN and color == COLORS['green']:
        camera.joystick.servos.tracking = True
    if event == cv2.EVENT_LBUTTONDOWN and color == COLORS['red']:
        camera.joystick.servos.tracking = False


def running(camera):
    global initialWidth, initialHeight, timeWithoutFace, previousMessage
    face_frame = None
    camera.canvases[0].frame = camera.cam.capture_array()
    mini_frame = cv2.resize(camera.canvases[0].frame, (int(initialWidth *.25), int(initialHeight *.25)))
    grey_frame = cv2.cvtColor(mini_frame, cv2.COLOR_BGR2GRAY)

    faces = faceFinder.detectMultiScale(grey_frame, scaleFactor=1.1, minNeighbors=5, minSize=(30,30))
    if len(faces): 
        speechLine = 'Human face acquired. Awaiting further instructions.'
        if previousMessage == speechLine and timeWithoutFace > 75:
            toSpeak.put(speechLine)
            previousMessage = speechLine
        if previousMessage != speechLine:
            toSpeak.put(speechLine)
            previousMessage = speechLine
        timeWithoutFace = 0
    if not len(faces) and timeWithoutFace > 300: 
        speechLine = 'Human face not detected. Continuing to scan.'
        toSpeak.put(speechLine)
        previousMessage = speechLine
        timeWithoutFace = 0
    if not len(faces): timeWithoutFace += 1
    multiplier = 1 / .25
    for (x, y, width, height) in faces:
        face_frame = grey_frame[
            y : y + height,
            x : x + width
        ]

        x, y, width, height = int(x * multiplier), int(y * multiplier), int(width * multiplier), int(height * multiplier) 

        camera.canvases[0].vectors.append(
            Rectangle({
                'upperLeft': (x, y),
                'lowerRight': (x + width, y + height),
                'color': (255, 255, 255)
            })
        )

        eyes = eyeFinder.detectMultiScale(face_frame, scaleFactor=1.1, minNeighbors=5, minSize=(15,15))

        for (eyeX, eyeY, eyeWidth, eyeHeight) in eyes:
            eyeX, eyeY, eyeWidth, eyeHeight = int((eyeX * multiplier)), int((eyeY * multiplier)), int(eyeWidth * multiplier), int(eyeHeight * multiplier) 

            camera.canvases[0].vectors.append(
                Rectangle({
                    'upperLeft': (eyeX + x, eyeY + y),
                    'lowerRight': (eyeX + x + eyeWidth, eyeY + y + eyeHeight),
                    'color': (255, 255, 0)
                })
            )    
    camera.canvases[0].show(frames_count=camera.frames_count)

    if len(faces) and camera.joystick.servos.tracking:
        face_center = (int(faces[0][0] * multiplier + (faces[0][2] - 1) / 2 * multiplier), int(faces[0][1] * multiplier + (faces[0][3] - 1) / 2 * multiplier))

        difference = {
            'x': face_center[0] - int((camera.canvases[0].width - 1) / 2),
            'y': face_center[1] - int((camera.canvases[0].height - 1) / 2) 
        }
        # Proportional tracking:
        panAngle = int(camera.joystick.servos.panAngle - difference['x'] / 50 / 3)
        tiltAngle = int(camera.joystick.servos.tiltAngle + difference['y'] / 50 / 3)

        camera.joystick.servos.set(panAngle, tiltAngle)

try:
    camera.joystick.servos.set(-20, -20)
    camera.joystick.servos.tracking = False
    threading.Thread(target=speak, daemon=True).start()
    threading.Thread(target=listen, daemon=True).start()
    toSpeak.put("Commence operation 'Destroy All Humans'")
    while running:
        if not commands.empty():
            command = commands.get()
            if  command == 'track':
                camera.joystick.servos.tracking = True
            if command == 'release':
                camera.joystick.servos.tracking = False
        if button.value(): camera.joystick.servos.tracking = not camera.joystick.servos.tracking
        camera.run(running).mouse(mouse)
    camera.joystick.servos.reset()
except CameraTerminated:
    camera.joystick.servos.reset()
