from fusion_hat.pin import Pin, Mode
from fusion_hat.stt import STT
from fusion_hat.tts import Piper
import sys

red_led_pin = 17
red_led = Pin(red_led_pin, mode= Mode.OUT)

stt = STT('en-us')
tts = Piper(model='en_US-lessac-high')

print('Awaiting your instructions...')
tts.say('Awaiting your instructions')

while True:
    command = stt.listen(stream=False)
    print(command)

    if command == 'on':
        tts.say('Okay, I will turn the LED on.')
        red_led.high()
    if command == 'off':
        tts.say('Got it, I will turn the LED off.')
        red_led.low()
    if command == 'exit' or command == 'quit':
        tts.say('Have a nice day!')
        red_led.low()
        sys.exit()