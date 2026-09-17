from camera_test import Camera, CameraTerminated
import sys

if __name__ == '__main__':
    try:
        camera = Camera('Lesson 17', size=[1280, 720], coordinates=[200, 400])
        camera.start()
        camera.run(options={
            'rectangle0': {
                'color': (255, 0, 0),   
                'upperLeft': (int((camera.width - 1) * .1), int((camera.height - 1) * .1)),
                'lowerRight': (int((camera.width - 1) * .9), int((camera.height - 1) * .9)),
                'thickness': 3
            },
            'rectangle1': {
                'upperLeft': (int((camera.width - 1) * .3), int((camera.height - 1) * .3)),
                'lowerRight': (int((camera.width - 1) * .7), int((camera.height - 1) * .7)),
                'thickness': -1,
                'animate': True,
            },
            'line': {
                'start': (int((camera.width - 1) * .1), int((camera.height - 1) * .1)),
                'end': (int((camera.width - 1) * .9), int((camera.height - 1) * .9)),
                'color': (255, 0, 255)
            },
            'arrowedLine': {
                'start': (int((camera.width - 1) * .7), int((camera.height - 1) * .3)),
                'end': (int((camera.width - 1) * .3), int((camera.height - 1) * .7)),
                'color': (100, 55, 150),
            },
            'circle0': {
                'color': (0, 255, 255)
            },
            'circle1': {
                'center': (int((camera.width - 1) * .7), int((camera.height - 1) * .3)),
                'radius': int((camera.width - 1) * .05), 
                'color': (200, 50, 50),
                'thickness': -1
            },
            'circle2': {
                'center': (int((camera.width - 1) * .7), int((camera.height - 1) * .7)),
                'radius': int(camera.width * .01),
                'thickness': int(camera.width / 500)
            },
            'circle3': {
                'center': (int((camera.width -1 ) * .3), int((camera.height - 1) * .3)),
                'radius': 25,
                'color': (100, 20, 50)
            },
            'circle4': {
                'center': (int((camera.width - 1) * .3), int((camera.height - 1) * .7)),
                'color': (20, 20, 20)
            },
            'fps': {}
        })
    except CameraTerminated:
        sys.exit()