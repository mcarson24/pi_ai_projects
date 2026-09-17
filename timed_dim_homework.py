from fusion_hat.pin import Pin, Mode
import time
import threading
import sys

red_led = Pin(17, mode=Mode.OUT)
sleep_duration = 0.25
active = True

def blink():
    while active:
        red_led.high()
        time.sleep(sleep_duration)
        red_led.low()
        time.sleep(sleep_duration)    

def main():
    threading.Thread(target=blink, daemon=True).start()
    
    while True:
        try:
            global sleep_duration, active
            sleep_input = input('How long should the interval be? ')
            if sleep_input == 'q':
                raise KeyboardInterrupt
            sleep_duration = float(sleep_input)
            time.sleep(.25)
        except KeyboardInterrupt:
            active = False
            red_led.low()
            print('All done!')
            sys.exit()

if __name__ == '__main__':
    main()
