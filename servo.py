from fusion_hat.servo import Servo
from fusion_hat.adc import ADC
from numpy import interp
import time

panPin = 2
tiltPin = 3
tiltPotPin = 0
panPotPin = 2

servoPan = Servo(panPin)
servoTilt = Servo(tiltPin)
tiltPot = ADC(tiltPotPin)
panPot = ADC(panPotPin) 

while True:
    tiltPotVal = tiltPot.read()
    panPotVal = panPot.read()
    convertTiltVal = interp(tiltPotVal, [0, 4095], [-90, 90])
    convertPanVal = interp(panPotVal, [0, 4095], [-90, 90])
    if (convertTiltVal > 40):
        convertTiltVal = 40
    servoTilt.angle(convertTiltVal)
    servoPan.angle(convertPanVal)
    print(f"Tilt Angle: {convertTiltVal} Pan Angle: {convertPanVal}")
    time.sleep(.1)