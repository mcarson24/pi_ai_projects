from fusion_hat.adc import ADC
from PWMPin import PWMPin
from numpy import interp
from fusion_hat.tts import Piper
import time
import threading

ryan = Piper()
ryan.set_model('en_US-lessac-high')

def convert_pot_value_to_led():
    return round(interp(potentiometer.read(), [0, 4095], [0, 100]))

potentiometer_pin = 3
potentiometer = ADC(potentiometer_pin)
last_led_brightness = convert_pot_value_to_led()
last_announced_brightness = None

def announce_brightness():
    ryan.say(f"The LED is at {last_led_brightness} percent.")

def timed_announce():
    global last_led_brightness, last_announced_brightness

    while True:
        time.sleep(3)
        if (last_announced_brightness != last_led_brightness):
            announce_brightness()
            last_announced_brightness = last_led_brightness


leds = {
    'red': {
        'pin': 5
    },
    'green': {
        'pin': 6
    },
    'blue': {
        'pin': 7
    }
}

for pin in leds.values():
    pin.update({
        'pwm': PWMPin(pin['pin'])
    })

t = threading.Thread(target=timed_announce)
t.start()

while True:
    mapped_potentionmeter_value = convert_pot_value_to_led()
    for led in leds.values():
        led['pwm'].pwp(last_led_brightness)
    last_led_brightness = mapped_potentionmeter_value

