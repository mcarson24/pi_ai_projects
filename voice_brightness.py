from PWMPin import PWMPin
from fusion_hat.stt import STT
import sys
import time

red_led = PWMPin(5)
stt = STT('en-us')

if __name__ == '__main__':
    while True:
        try:
            print('Awaiting instructions...')
            command = stt.listen(stream=False)
            print(command)
            
            if command == 'up' and red_led.pwp != 100:
                red_led.pwp += 25
            if command == 'down' and red_led.pwp != 0 :
                red_led.pwp -= 25
            if command == 'off':
                red_led.pwp = 0
            if command == 'on':
                red_led.pwp = 100
            if command == 'quit':
                raise KeyboardInterrupt
            
            print(f"LED brightness is now at {red_led.pwp}%")
            red_led.pulse()
            time.sleep(.1)
        except KeyboardInterrupt:
            red_led.off()
            sys.exit()