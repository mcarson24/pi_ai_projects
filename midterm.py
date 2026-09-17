from Camera import Camera, CameraTerminated
from CameraServo import CameraServo
from objects.Canvas import Canvas
from objects.Rectangle import Rectangle
from objects.Objects import Circle, FPSDisplay
import cv2

# TODO:
# Track an object
# Create a box around the object
# Track center of the box 
# Keep the camera centered on the object

camera = Camera([
    Canvas('Midterm', 1280, 720, [
        FPSDisplay()
    ]),
    Canvas('Midterm - Mask', int(1280 / 2), int(720 / 2), [], coordinates=[1280 + 100, 100]),
    Canvas('Midterm - Composite', int(1280 / 2), int(720 / 2), [], coordinates=[1280 + 100, int(720 / 2) + 100])
])

tennis_ball = {
    'lower': (30, 100, 100),
    'upper': (43, 255, 255)
}

def run(camera):
    main_canvas = camera.canvases[0]
    mask_canvas = camera.canvases[1]
    main_canvas.frame = camera.cam.capture_array()
    # Remove vectors from the previous frame
    main_canvas.resetVectors()
    mask_canvas.frame = cv2.cvtColor(main_canvas.frame, cv2.COLOR_BGR2HSV)

    mask = cv2.inRange(mask_canvas.frame, tennis_ball['lower'], tennis_ball['upper'])
    mask_canvas.frame = mask
    mask_canvas.show()

    camera.canvases[2].frame = cv2.bitwise_and(main_canvas.frame, main_canvas.frame, mask=mask)
    camera.canvases[2].show()

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    main_canvas.vectors.insert(1, 
        Circle({
            'center': (int(main_canvas.width * .5), int(main_canvas.height * .5)),
            'radius': 3,
            'color': (0, 0, 0),
            'thickness': -1
        })
    )

    if contours:
        largest_contour = max(contours, key = cv2.contourArea)
        if cv2.contourArea(largest_contour) > 1000:
            box = cv2.boundingRect(largest_contour)
            main_canvas.vectors.insert(2,
                Rectangle({
                    'upperLeft': (box[0], box[1]),
                    'lowerRight': (box[0] + box[2], box[1] + box[3]),
                })
            )
            object_box_center = (box[0] + int((box[2] - 1) / 2), box[1] + int((box[3] - 1) / 2))
            main_canvas.vectors.insert(3,
                Circle({
                    'center': object_box_center,
                    'radius': int(main_canvas.height * .05),
                    'thickness': int(main_canvas.width / 300),
                    'color': (0, 0, 255)
                })
            )
            difference = {
                'x': object_box_center[0] - int((main_canvas.width - 1) / 2),
                'y': object_box_center[1] - int((main_canvas.height - 1) / 2) 
            }
            
            # move camera until the centers of the two circles are within a certain range
            # get the main canvas center within 40px x and y of the object box center values

            # Camera field-of-view is 65 degrees
            # from center of camera to edge should be (65 / 2)

    

            # if (abs(difference['x']) > 60 or abs(difference['y']) > 60):
            #     if difference['x'] < 0:
            #         camera.joystick.servos.pan(1)
            #     if difference['x'] > 0:
            #         camera.joystick.servos.pan(-1)
            #     if difference['y'] < 0:
            #         camera.joystick.servos.tilt(-1)
            #     if difference['y'] > 0:
            #         camera.joystick.servos.tilt(1)
    
            # Proportional tracking:
            panAngle = int(camera.joystick.servos.panAngle - difference['x'] / 50 / 3)
            tiltAngle = int(camera.joystick.servos.tiltAngle + difference['y'] / 50 / 3)

            camera.joystick.servos.set(panAngle, tiltAngle)

    main_canvas.show(frames_count=camera.frames_count)

try:
    while True:
        camera.run(run)
except CameraTerminated:
    camera.joystick.servos.reset()
except KeyboardInterrupt:
    print('Okay')