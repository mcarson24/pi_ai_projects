import Camera
from objects.Canvas import Canvas
from objects.Box import Box
import objects.Objects as Objects
from objects.Rectangle import Rectangle
import cv2

# Lesson 24 homework:
#   - left-clicking on the camera screen gives the top-left coordinate
#   - releasing left-click on the camera screen gives the bottom right coordinate 

camera = Camera.Camera([
    Canvas('Lesson 24', 1280, 720, [
        Objects.FPSDisplay(),
    ])
])


vectors = len(camera.canvases[0].vectors)
roi = Box()
box = Box()
rgb = Canvas('User Selection', 100, 100, coordinates=[camera.canvases[0].width + 100, 100])
grey = Canvas('User Selection (grey)', 100, 100, coordinates=[camera.canvases[0].width + 100, 500 + 129])

def mouseAction(camera, event, x, y, flags, params):
    camera.canvases[0].vectors = camera.canvases[0].vectors[0:vectors]
    # Draw rectangle on screen
    if (camera.user_context['clicked']):
        camera.canvases[0].vectors.append(
            Rectangle({
                'upperLeft': box.start,
                'lowerRight': (x,y),
                'color': (0, 255, 255)
            })
        )

    if event == cv2.EVENT_LBUTTONDOWN:
        camera.user_context['clicked'] = True
        box.start = [x,y]
    if event == cv2.EVENT_LBUTTONUP:
        camera.user_context['clicked'] = False
        if Box.valid(box.start, [x,y]):
            roi.start = box.start
            roi.end = [x,y]
            rgb.coordinates = [camera.canvases[0].width + 100, 100]
            grey.coordinates = [camera.canvases[0].width + 100, (roi.end[1] - roi.start[1]) + 129]
            roi.moved=True
            print(roi)
        else:
            # Replace rectangle on screen with a red rectangle; the
            # user did not drag the box upper-left to lower-right  
            camera.canvases[0].vectors[vectors] = Rectangle({
                'upperLeft': box.start,
                'lowerRight': (x,y),
                'color': [0, 0, 255]
            })
        box.reset()

    camera.user_context['current_event'] = event

def run(camera): 
    main = camera.canvases[0]
    main.frame = camera.cam.capture_array()
    main.show(frames_count=camera.frames_count)
    
    if roi.start and roi.end and Box.valid(roi.start, roi.end):
        frame = camera.canvases[0].frame[
            roi.start[1]:roi.end[1],
            roi.start[0]:roi.end[0]
        ].copy()
        height = roi.end[1] - roi.start[1]
        width = roi.end[0] - roi.start[0]
        
        rgb.height = height
        rgb.width = width
        rgb.frame = frame

        grey.width = width
        grey.height = height
        grey.frame = cv2.cvtColor(rgb.frame, cv2.COLOR_BGR2GRAY)

        rgb.show(moved=roi.moved)
        grey.show(moved=roi.moved)
        roi.moved=False
try:
    while True:
        camera.run(run).mouse(mouseAction)  
except KeyboardInterrupt:   
    pass