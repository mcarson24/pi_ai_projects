import time
from PWMPin import PWMPin
from fusion_hat.adc import ADC
from numpy import interp

pins = {
    'red': {
        'pin': 5,
    },
    'green': {
        'pin': 6
    },
    'blue': {
        'pin': 7
    }
}

for pin in pins.values():
    pin.update({ 'PWM': PWMPin(pin['pin']) })

pot_pin = 3
pot = ADC(pot_pin)

while True:
    potVal = pot.read()
    convert_val = interp(potVal, [0, 4095], [0, 100])
    print(f"Analog In: {round(convert_val)}")
    for pin in pins.values():
        pin['PWM'].pulse(convert_val)
    time.sleep(.1)
