from abc import ABC, abstractmethod 
import cv2

class DrawableObject(ABC):
    "Interface for objects drawable on camera."
    def __init__(self, overrides = {}):
        self.overrides = overrides
        self.animating = False
        self.next_frame = {
            'upperLeft': (15, 15),
            'lowerRight': (415, 215),
            'direction': {
                'x': True,
                'y': True
            }   
        }   
    
    @abstractmethod
    def draw(self, frame, config, canvas = None) -> None:
        pass

    def defaults(self, canvas):
        return {
            'upperLeft': (int((canvas.width - 1) * .1), int((canvas.height - 1) * .1)),
            'lowerRight': (int((canvas.width - 1) * .9), int((canvas.height - 1) * .9)),
            'start': (int((canvas.width - 1) * .03), int((canvas.height -1 ) * .08)),
            'end': (int(canvas.width - 50), int(canvas.height - 50)),
            'center': (int((canvas.width - 1) / 2), int((canvas.height - 1) / 2)),
            'radius': int((canvas.height - 1) * .1),
            'color': (0, 255, 0), # Green (Bl, Gr, Re)
            'thickness': int(canvas.width / 250),
            'textStart': (int(canvas.width * .01), int(canvas.height * .05)),
            'fontFace': cv2.FONT_HERSHEY_SIMPLEX,
            'fontThickness': int(canvas.width / 450),
            'fontScale': canvas.height * .0015,
            'bounce': False,
            'frames': 30,
            'speed': 4,
        }
        