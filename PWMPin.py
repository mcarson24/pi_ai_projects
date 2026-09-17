from fusion_hat.pwm import PWM

class PWMPin(PWM):
    def __init__(self, pin, frequency = 200):
        self.pin = pin
        self.frequency = frequency
        self.pwp = 0
        super().__init__(pin)
        super().freq(frequency)
    
    def getFrequency(self):
        return self.frequency
    
    def setFrequency(self, frequency):
        self.frequency = frequency
        super().freq(frequency)
        
    def off(self):
        self.pwp = 0
        self.pulse()
        super().enable(False)

    def pulse(self, pwp = False):
        pwp = pwp or self.pwp
        super().pulse_width_percent(pwp)
        