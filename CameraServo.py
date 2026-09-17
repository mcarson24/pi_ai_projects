from fusion_hat.servo import Servo

class CameraServo():
    def __init__(self, panServoPin, tiltServoPin):
        self.panServo = Servo(panServoPin)
        self.tiltServo = Servo(tiltServoPin)
        self.panAngle = 0
        self.tiltAngle = 0
        self.tracking = True
        self.reset()

    def pan(self, delta):
        self.panAngle += delta
        self.panServo.angle(self.panAngle)

    def tilt(self, delta):
        self.tiltAngle += delta
        self.tiltServo.angle(self.tiltAngle)

    def set(self, pan = None, tilt = None):
        if not self.tracking: return
        self.panAngle = pan or self.panAngle
        self.tiltAngle = tilt or self.tiltAngle
        self.panServo.angle(self.panAngle)
        self.tiltServo.angle(self.tiltAngle)

    def reset(self):
        self.panAngle = 0
        self.tiltAngle = 0
        self.panServo.angle(0)
        self.tiltServo.angle(0)
