from Drawable import DrawableObject
import cv2

class Circle(DrawableObject):
    def draw(self, frame, config, canvas):
        config = config | self.defaults(canvas) | self.overrides

        return cv2.circle(frame, config['center'], config['radius'], config['color'], config['thickness'])

class Text(DrawableObject):
    def draw(self, frame, config, canvas):
        config = self.defaults(canvas) | config | self.overrides

        return cv2.putText(frame, config['text'], config['start'], config['fontFace'], config['fontScale'], config['color'], config['fontThickness'])

class FPSDisplay(DrawableObject):
    def draw(self, frame, config, canvas):
        config = config | self.overrides | { 'text': str(round(config['frames_count'], 1)) + ' fps '}
        return Text().draw(frame, config, canvas)

class Line(DrawableObject):
    def draw(self, frame, config, canvas):
        config = self.defaults(canvas) | config | self.overrides

        return cv2.line(frame, config['start'], config['end'], config['color'], config['thickness'])

class Arrow(DrawableObject):
    def draw(self, frame, config, canvas):
        config = self.defaults(canvas) | config | self.overrides
        
        return cv2.arrowedLine(frame, config['start'], config['end'], config['color'], config['thickness'])