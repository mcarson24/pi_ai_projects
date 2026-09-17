import time
import board
import adafruit_ssd1306
from PIL import Image, ImageDraw

class OLEDDisplay():
    I2C_ADDRESS = 0x3c

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.display = adafruit_ssd1306.SSD1306_I2C(width, height, board.I2C(), addr=self.I2C_ADDRESS)
        self.canvas = DrawCanvas(width, height)

    def show(self, seconds:int = 0):
        self.display.image(self.canvas.image)
        self.display.show()
        if seconds: time.sleep(seconds)

    def new_frame(self):
        self.canvas = DrawCanvas(self.width, self.height)

    def clear(self):
        self.canvas = DrawCanvas(self.width, self.height)
        self.show()

class DrawCanvas():
    def __init__(self, width:int, height:int):
        self.image = Image.new('1', (width, height))

    def draw(self):
        return ImageDraw.Draw(self.image)