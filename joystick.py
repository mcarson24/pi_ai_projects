from fusion_hat.adc import ADC
import RPi.GPIO as GPIO
from CameraServo import CameraServo
import time

class Joystick:
    yIncrementBegin = 3000
    yDecrementBegin = 3500
    xIncrementBegin = 3400
    xDecrementBegin = 3200
    
    def __init__(self, tiltPotentiometerPin, panPotentiometerPin, buttonPin):
        self.tiltPotentiometer = ADC(tiltPotentiometerPin)
        self.panPotentiometer = ADC(panPotentiometerPin)
        self.buttonPin = buttonPin
        self.servos = CameraServo(2, 3)
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(buttonPin, GPIO.IN, pull_up_down = GPIO.PUD_UP)

    def run(self):
        if self.left() and self.servos.panAngle > -50:
            self.servos.pan(-1)
        if self.right() and self.servos.panAngle < 50:
            self.servos.pan(1)
        if self.up() and self.servos.tiltAngle > -60:
            self.servos.tilt(-1)
        if self.down() and self.servos.tiltAngle < 35:
            self.servos.tilt(1)
        if self.buttonPressed():
            self.servos.reset()
        time.sleep(.01)

    def right(self):
        if (self.panPotentiometer.read() > self.xIncrementBegin):
            return True
        return False
    
    def left(self):
        if (self.panPotentiometer.read() < self.xDecrementBegin):
            return True
        return False
        
    def up(self):
        if (self.tiltPotentiometer.read() < self.yIncrementBegin):
            return True
        return False
        
    def down(self):
        if (self.tiltPotentiometer.read() > self.yDecrementBegin):
            return True
        return False
                                        
    def buttonPressed(self):
        if (not GPIO.input(self.buttonPin)):
            return True
        return False