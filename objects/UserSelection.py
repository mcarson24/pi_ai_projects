import cv2
from objects.Canvas import Canvas

class UserSelection():
    def __init__(self, start = None, end = None):
        self.start = start
        self.end = end
        self.moved = False
        # self.color = None
        self.roi = {
            'start': None,
            'end': None
        }
        self.hue = {
            'lower': None,
            'upper': None
        }

        self.canvas = Canvas('User Selection', 100, 100, coordinates=[1280 + 640 + 100, 100])
        

    def reset(self):
        self.start = None

    def height(self):
        return self.end[1] - self.start[1]

    def width(self):
        return self.end[0] - self.start[0]

    def center(self):
        return (self.roi['start'][1] + int(self.height() / 2), self.roi['start'][0] + int(self.width() / 2))

    def set_end(self, end):
        self.end = end
        self.canvas.height = self.height()
        self.canvas.width = self.width()

    def getHue(self, frame):
        frame = frame[self.start[1]:self.end[1],self.start[0]:self.end[0]]
        hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        # hsv = hsv_frame[self.center()]
        # Sets Hue range for the hsv value
        average = cv2.mean(hsv_frame)
        self.hue['lower'] = (average[0] - 10, average[1] - 50, average[2] - 50)
        self.hue['upper'] = (average[0] + 10, average[1] + 50, average[2] + 50)

    def hasColors(self):
        return self.hue['lower'] and self.hue['upper']

    def isValid(self):
        if not self.roi['start'] or not self.roi['end']: return False
        return self.roi['start'][0] < self.roi['end'][0] \
                    and self.roi['start'][1] < self.roi['end'][1]

    @classmethod
    def valid(cls, start, end):
        return start[0] < end[0] \
            and start[1] < end[1]