from objects.Canvas import Canvas
from Camera import Camera, CameraTerminated
from objects.Rectangle import Rectangle
from objects.Objects import FPSDisplay
import sys
import cv2


menu_bar_height = 65
initial_size = { 'width': 640, 'height': 360}   
canvases = [
    Canvas('Lesson 20',initial_size['width'], initial_size['height'], [
        FPSDisplay(),
        Rectangle({
            'bounce': True
        })
    ], [100, menu_bar_height]),
    Canvas('Lesson 20 (small)', int(initial_size['width'] / 2), int(initial_size['height'] / 2), [
    ], [100, int(initial_size['height'] + menu_bar_height + 30)]),
    Canvas('Lesson 20 (small, greyscale)', int(initial_size['width'] / 2), int(initial_size['height'] / 2), [
    ], [int(initial_size['width'] / 2) + 100, int(initial_size['height'] + menu_bar_height + 30)])
]

def more_windows(camera):
    small_frame = cv2.resize(camera.frame, (int(canvases[0].width / 2), int(canvases[0].height / 2)))
    canvases[1].attachTo(small_frame, camera.frames_count)
    cv2.imshow(canvases[1].name, small_frame)

    grey_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2GRAY)
    canvases[2].attachTo(grey_frame, camera.frames_count)
    cv2.imshow(canvases[2].name, grey_frame)

    camera.canvases[0].attachTo(camera.frame, camera.frames_count)
    cv2.imshow(camera.canvases[0].name, camera.frame)

    for i in range(0, 5):
        canvas_name = 'Grey Frame ' + str(i + 1)
        cv2.namedWindow(canvas_name, cv2.WINDOW_GUI_NORMAL)
        cv2.resizeWindow(canvas_name, int(canvases[0].width / 4), int(canvases[0].height / 4))
        cv2.moveWindow(canvas_name, (canvases[0].width) + 100, int(canvases[0].height / 4) * (i + 1) + (i * 25) - 25)
        new_frame = cv2.resize(grey_frame, (int(canvases[0].width / 4), int(canvases[0].height / 4)))
        cv2.imshow(canvas_name, new_frame)

try:
    camera = Camera(canvases)
    camera.run(more_windows)
except CameraTerminated:
    sys.exit()