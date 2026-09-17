from Camera import Camera, CameraTerminated
from objects.Canvas import Canvas
from objects.Rectangle import Rectangle
from objects.Objects import FPSDisplay, Circle, Text, Line, Arrow
import cv2
import sys

if __name__ == '__main__':
    try:
        canvases = [
            Canvas('Lesson 18', 1280, 720, [
                Rectangle({
                    'upperLeft': (200, 200),
                    'lowerRight': (700, 500),
                    'color': (155, 200, 0),
                    'thickness': -1,
                    'bounce': True
                }),
                FPSDisplay({ 
                    'color': (0, 200, 255),
                    'start': (15, 45),
                    'fontFace': cv2.FONT_HERSHEY_TRIPLEX 
                }),
                Rectangle({
                    'color': (0, 0, 255),
                    'thickness': 2
                }),
                Line({
                    'start': (100, 100),
                    'end': (1000, 650),
                    'color': (250, 90, 75)
                }),
                Line({
                    'thickness': 1
                }),
                Arrow(),
                Circle({
                    'color': (255, 255, 255),
                    'thickness': -1    
                })
            ])
        ]
        camera = Camera(canvases)
        camera.run()
    except CameraTerminated:
        sys.exit()
