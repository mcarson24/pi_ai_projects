from fusion_hat.stt import STT
from fusion_hat.tts import Piper
from PWMPin import PWMPin
from colors import colors
import sys

tts = Piper(model='en_US-lessac-high')
stt = STT('en-us')
quit_commands = {'off', 'quit', 'exit', 'goodbye', 'bye'}

leds = {
    'red': PWMPin(5),
    'green': PWMPin(6),
    'blue': PWMPin(7)
}

try:
    tts.say('What color do you want to see, bro?')
    while True:
        command = stt.listen(stream=False)
        if command in quit_commands:
            raise KeyboardInterrupt
        if command in colors:
            leds['red'].pulse(colors[command].red)
            leds['green'].pulse(colors[command].green)
            leds['blue'].pulse(colors[command].blue)
            tts.say(colors[command].fact)
        else:   
            tts.say(f"I don't know the color {command}")
except KeyboardInterrupt:
    tts.say('Goodbye!')
    for led in leds.values():
        led.off()
    sys.exit()