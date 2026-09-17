import sys
import cv2
from Camera import Camera
from objects.Canvas import Canvas
from objects.Objects import FPSDisplay

starting_coords = { 'x': 100, 'y': 100 }
initial_size = { 'width': 640, 'height': 360}
menu_bar_height = 26

canvases = [
    Canvas('Lesson 22', initial_size['width'], initial_size['height'], [
        FPSDisplay({
            'color': (100, 255, 0)
        })
    ], [starting_coords['x'], starting_coords['y']]),
    Canvas('Lesson 22 (small)', int(initial_size['width'] / 2), int(initial_size['height'] / 2), [
        FPSDisplay({
            'color': (100, 0, 0),
        })
    ], [starting_coords['x'], starting_coords['y'] + initial_size['height'] + menu_bar_height]),
    Canvas('Lesson 22 (small, greyscale)', int(initial_size['width'] / 2), int(initial_size['height'] / 2), [
    ], [starting_coords['x'] + int(initial_size['width'] / 2), initial_size['height'] + starting_coords['y'] + menu_bar_height]),
    Canvas('Upper Left', int(initial_size['width'] * .25), int(initial_size['height'] * .25),[
        FPSDisplay({
            'color': (255, 0, 255)
        })
    ], [initial_size['width'] + starting_coords['x'], starting_coords['y']]),
    Canvas('Upper Right', int(initial_size['width'] * .25), int(initial_size['height'] * .25),[
    ], [initial_size['width'] + starting_coords['x'], int(initial_size['height'] / 4) + starting_coords['y'] + menu_bar_height]),
    Canvas('Lower Left', int(initial_size['width'] * .25), int(initial_size['height'] * .25),[
    ], [initial_size['width'] + starting_coords['x'], int((initial_size['height'] / 4 + menu_bar_height) * 2) + starting_coords['y']]),    
    Canvas('Lower Right', int(initial_size['width'] * .25), int(initial_size['height'] * .25),[
    ], [initial_size['width'] + starting_coords['x'], int((initial_size['height'] / 4 + menu_bar_height) * 3) + starting_coords['y']]),
]

def windows(camera: Camera):
    camera.frame[
        int(camera.size['height']/2):int(camera.size['height']/2 + 10), 
        int(camera.size['width']/2):int(camera.size['width']/2 + 10)
    ] = [0, 0, 255]
    roi = camera.frame[
        int(camera.size['height'] * .25) : int(camera.size['height'] * .75),
        int(camera.size['width'] * .25) : int(camera.size['width'] * .75)
    ].copy()


    roi[
        int(.25 * camera.size['height'] * .5): int(.75 * camera.size['height'] * .5),
        int(.25 * camera.size['width'] * .5): int(.75 * camera.size['width'] * .5)
    ] = [0, 0, 0]
    grey_frame = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)

    # Homework:
    # Four quarter-sized frames (upper-left, upper-right, lower-left, lower-right)
    frames = [
        {
            'roi': camera.frame[
                0 : int(camera.size['height'] * .5),
                0 : int(camera.size['width'] * .5)
            ],
            'canvas': canvases[3]
        },
        {
            'roi': camera.frame[
                0 : int(camera.size['height'] * .5),
                int(camera.size['width'] * .5) : int(camera.size['width'])
            ],
            'canvas': canvases[4]
        },
        {
            'roi': camera.frame[
                int(camera.size['height'] * .5) : int(camera.size['height']),
                0 : int(camera.size['width'] * .5)
            ],
            'canvas': canvases[5]
        },
        {
            'roi': camera.frame[
                int(camera.size['height'] * .5) : int(camera.size['height']),
                int(camera.size['width'] * .5) : int(camera.size['width'])
            ],
            'canvas': canvases[6]
        }
    ]
    
    for frame in frames:
        frame['canvas'].attachTo(frame['roi'].copy(), camera.frames_count)
        cv2.imshow(frame['canvas'].name, frame['roi'])


    camera.canvases[0].attachTo(camera.frame, camera.frames_count)
    cv2.imshow(camera.canvases[0].name, camera.frame)
    small_frame = cv2.resize(camera.frame, (int(canvases[0].width / 2), int(canvases[0].height / 2)))
    canvases[1].attachTo(small_frame, camera.frames_count)
    cv2.imshow(canvases[1].name, small_frame)
    canvases[2].attachTo(grey_frame, camera.frames_count)
    cv2.imshow(canvases[2].name, grey_frame)
    
try:
    camera = Camera(canvases)
    camera.run(windows)
except KeyboardInterrupt:
    sys.exit()