import time
import board
import neopixel_spi as neopixel
import colorsys
from fusion_hat.pin import Pin, Mode, Pull

button = Pin(22, mode=Mode.IN, pull=Pull.DOWN)
led = Pin(17, mode=Mode.OUT)

spi = board.SPI()
LED_COUNT = 12
PO = neopixel.GRB
strip = neopixel.NeoPixel_SPI(spi, LED_COUNT, pixel_order=PO, auto_write=False)

strip.fill(0)
strip.show()

colors = [
    [255, 0, 0],
    [0, 255, 0],
    [0, 0, 255],
    [0, 255, 255],
    [255, 0, 255],
    [255, 255, 0],
    [255, 128, 0],
    [128, 0, 255],
    [0, 255, 32],
    [255, 0, 128]
]

# for color in colors:
#     for (i, led) in enumerate(strip):
#         strip[i] = color
#         strip.show()
#         time.sleep(.05)

# for laps in range(6):
#     for step in range(360):
#         brightness = (math.sin(math.radians(step)) + 1) / 2
#         strip.fill([0, int(255 * brightness), int(64 * brightness)])
#         strip.show()
#         time.sleep(.005)

def runbow():
    for _ in range(10):
        for step in range(100):
            hue = step / 100
            for i in range(12):
                color = colorsys.hsv_to_rgb((hue + (i/12)) % 1, 1, 1)
                # color = colorsys.hsv_to_rgb(hue, 1, 1)
                strip[i] = ([int(color[0] * 255), int(color[1] * 255), int(color[2] * 255)]) 
            strip.show()
            time.sleep(.01)

running = False

try:
    while True:
        if button.value() and not running:
            running = True
            runbow()
        if not button.value() and not running:
            for led in range(12):
                if button.value(): break
                strip.fill(0)
                strip[led] = (0, 74, 0)
                strip[(led + 6) % 12] = (0, 74, 0)
                strip.show() 
                time.sleep(.05)
        running = False
        

except KeyboardInterrupt:
    strip.fill(0)
    strip.show()

strip.fill(0)
strip[0] = (255, 255, 255)
strip.show()
time.sleep(2)

strip.fill(0)
strip.show()
