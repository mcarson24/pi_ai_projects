from Camera import Camera, CameraTerminated
from objects.Canvas import Canvas
from objects.Rectangle import Rectangle
from objects.Objects import FPSDisplay, Text
import cv2

camera = Camera([
    Canvas('Lesson 26', 1280, 720, [
        FPSDisplay(),
        Text({
            'start': (45, 100),
            'text': 'Suck my ass!'
        , 'color': (0, 0, 255)})
    ], [0, 65]),
    Canvas('Mask', int(1280 / 2), int(720 / 2), coordinates=[1280,65]),
    Canvas('Composite', int(1280 / 2), int(720 / 2), coordinates=[1280, int(720 / 2) + 65])
])


def setup(camera, event, x, y, flags, params):
    camera.canvases[0].vectors = camera.canvases[0].vectors[0:1]
    hsv_values = cv2.cvtColor(camera.canvases[0].frame, cv2.COLOR_BGR2HSV)
    mouse = f"Mouse Position: ({x}, {y})"
    pixel = f"Pixel Color: {hsv_values[y,x]}"

    mouse_vector = Text({'start': (45, 100), 'text': mouse, 'color': (0, 0, 255)})
    pixel_vector = Text({'start': (45, 150), 'text': pixel, 'color': (0, 0, 255)})
    
    camera.canvases[0].vectors.append(mouse_vector)
    camera.canvases[0].vectors.append(pixel_vector)

def cam(camera):
    lower = (30, 75, 55)
    upper = (43, 255, 255)
    main_canvas = camera.canvases[0]
    mask_canvas = camera.canvases[1]

    main_canvas.frame = camera.cam.capture_array()

    mask_canvas.frame = cv2.cvtColor(main_canvas.frame, cv2.COLOR_BGR2HSV)

    mask = cv2.inRange(mask_canvas.frame, lower, upper)
    mask_canvas.frame = mask
    mask_canvas.show()

    camera.canvases[2].frame = cv2.bitwise_and(main_canvas.frame, main_canvas.frame, mask=mask)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE) 
    if contours:
        # cv2.drawContours(main_canvas.frame, contours, -1, (255,0,0), 3)
        largest = max(contours, key = cv2.contourArea)
        area = cv2.contourArea(largest)
        if area > 200:
            main_canvas.vectors = main_canvas.vectors[0: len(main_canvas.vectors) -1]
            # cv2.drawContours(main_canvas.frame, largest, -1, (255,0,0), 3)
            box = cv2.boundingRect(largest)
            print(box)
            main_canvas.vectors.append(Rectangle({
                'upperLeft': (box[0], box[1]),
                'lowerRight': (box[0] + box[2], box[1] + box[3]),
                'color': (175, 50, 175)
            }))
    camera.canvases[2].show()
    main_canvas.show(frames_count=camera.frames_count)
try:
    while True:
        camera.run(cam).mouse(setup)
except CameraTerminated:
    print('okay')