from joystick import Joystick
import time
from CameraServo import CameraServo

joystick = Joystick('A1', 'A0', 4)
camera = CameraServo(2, 3)
camera.reset()
while True:
    if joystick.left() and camera.panAngle > -50:
        camera.pan(-1)
        print('moving left')
    if joystick.right() and camera.panAngle < 50:
        camera.pan(1)
        print('moving right')
    if joystick.up() and camera.tiltAngle > -60:
        camera.tilt(-1)
        print('moving up')
    if joystick.down() and camera.tiltAngle < 35:
        camera.tilt(1)
        print('moving down')
    if joystick.buttonPressed():
        camera.reset()
        print('button pressed')
    time.sleep(.005)