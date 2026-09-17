from fusion_hat.pin import Pin, Mode
import time

red_led_pin = 17
red_led = Pin(red_led_pin, mode = Mode.OUT)

for i in range(10):
    red_led.high()
    time.sleep(.125)
    red_led.low()
    time.sleep(.125)