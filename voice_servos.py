from camera_test import Camera
from CameraTerminated import CameraTerminated
from fusion_hat.stt import STT
from CameraServo import CameraServo
from queue import Queue
from tools import quit_commands
import threading
import time
import sys

camera_servo = CameraServo(2, 3)
servoStep = 10

stt = STT('en-us')
camera = Camera()
camera_running = True
commands = Queue()

def run_camera():
    global camera_running
    try:
        camera.start()
        camera.run()
        camera_running = True
    except CameraTerminated:
        camera_servo.reset()
        camera_running = False

def await_input():
    while camera_running:
        commands.put(stt.listen(stream=False))

try:
    threading.Thread(target=run_camera, daemon=True).start()
    threading.Thread(target=await_input, daemon=True).start()
    while True:
        if not camera_running:
            raise KeyboardInterrupt
        if commands.empty(): continue
        command = commands.get()
        if command in quit_commands:
            raise KeyboardInterrupt
        if command == 'up' and camera_servo.tiltAngle > -90:
            camera_servo.tilt(-abs(servoStep))
        if command == 'down' and camera_servo.tiltAngle < 45:
            camera_servo.tilt(abs(servoStep))
        if command == 'right' and camera_servo.panAngle < 90:
            camera_servo.pan(abs(servoStep))
        if command == 'left' and camera_servo.panAngle > -90:
            camera_servo.pan(-abs(servoStep))
        print(f"Tilt: {camera_servo.tiltAngle} Pan: {camera_servo.panAngle}")
        time.sleep(.1)
except KeyboardInterrupt:
    camera_running = False
    camera_servo.reset()
    sys.exit()