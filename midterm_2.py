from Camera import *
from objects.Canvas import *
from objects.UserSelection import *
from objects.Rectangle import *
from objects.Objects import Circle, FPSDisplay
from fusion_hat.pin import Pin, Mode, Pull
import cv2

# TODO:
# Track an object
# Create a box around the object
# Track center of the box 
# Keep the camera centered on the object

width = 1280
height = 720

user_selection = UserSelection()
button = Pin(22, mode=Mode.IN, pull=Pull.DOWN)

camera = Camera([
    Canvas('Midterm', width, height, [
        FPSDisplay(),
        Circle({
            'center': (int(width * .5), int(height * .5)),
            'radius': 3,
            'color': (0, 0, 0),
            'thickness': -1
        }),
        Circle({
            'center': (int(width * .90), int(height * .05)),
            'color': (0, 255, 0),
            'radius': 25,
            'thickness': -1
        }),
        Circle({
            'center': (int(width * .95), int(height * .05)),
            'color': (0, 0, 255),
            'radius': 25,
            'thickness': -1
        })
    ])
])

def controls_clicked(x,y):
    frame = camera.canvases[0].frame[y, x]
    return (frame[0], frame[1], frame[2]) == (0, 0, 255) or (frame[0], frame[1], frame[2]) == (0, 255, 0)

def draw_rectangle(camera, event, x, y):
    # Draw rectangle on screen
    if (camera.user_context['clicked']):
        camera.canvases[0].vectors.insert(6,
            Rectangle({
                'upperLeft': user_selection.start,
                'lowerRight': (x,y),
                'color': (0, 255, 255)
            })
        )

    if event == cv2.EVENT_LBUTTONDOWN and not controls_clicked(x,y):
        camera.user_context['clicked'] = True
        user_selection.start = [x,y]
    if event == cv2.EVENT_LBUTTONUP and not controls_clicked(x, y):
        camera.user_context['clicked'] = False
        if UserSelection.valid(user_selection.start, [x,y]):
            user_selection.roi = {
                'start': user_selection.start,
                'end': [x,y]
            }
            user_selection.set_end([x,y])
            user_selection.canvas.coordinates = [camera.canvases[0].width + 100, 100]
            user_selection.canvas.frame = []
            user_selection.moved=True
            user_selection.getHue(camera.canvases[0].frame)
        else:
            # Replace rectangle on screen with a red rectangle; the
            # user did not drag the box upper-left to lower-right  
            camera.canvases[0].vectors.append(Rectangle({
                'upperLeft': user_selection.start,
                'lowerRight': (x,y),
                'color': [0, 0, 255]
            }))
        user_selection.reset()

    camera.user_context['current_event'] = event

camera.joystick.servos.tracking = False
def mouse(camera, event, x, y, flags, params):
    frame = camera.canvases[0].frame
    color = [frame[y, x][0], frame[y, x][1], frame[y, x][2]]
    if event == cv2.EVENT_LBUTTONDOWN and color == [0, 255, 0]:
        camera.joystick.servos.tracking = True
    if event == cv2.EVENT_LBUTTONDOWN and color == [0, 0, 255]:
        camera.joystick.servos.tracking = False

    draw_rectangle(camera, event, x, y)

def run(camera):
    main_canvas = camera.canvases[0]
    main_canvas.frame = camera.cam.capture_array()
    if user_selection.hasColors():
        camera.canvases.append(Canvas('Midterm - Mask', int(width / 2), int(height / 2), [], coordinates=[width + 100, 100]))
        camera.canvases.append(Canvas('Midterm - Composite', int(width / 2), int(height / 2), [], coordinates=[width + 100, int(height / 2) + 100]))
        mask_canvas = camera.canvases[1]
        
        mask_canvas.frame = cv2.cvtColor(main_canvas.frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(mask_canvas.frame, user_selection.hue['lower'], user_selection.hue['upper'])
        mask_canvas.frame = mask
        mask_canvas.show()
        camera.canvases[2].frame = cv2.bitwise_and(main_canvas.frame, main_canvas.frame, mask=mask)
        camera.canvases[2].show()

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        if user_selection.isValid():
            frame = camera.canvases[0].frame[
                user_selection.roi['start'][1]:user_selection.roi['end'][1],
                user_selection.roi['start'][0]:user_selection.roi['end'][0]
            ].copy()
        
            if not len(user_selection.canvas.frame):
                user_selection.canvas.frame = frame
        
            user_selection.canvas.show(moved=user_selection.moved)
            user_selection.moved=False

        if contours:
            largest_contour = max(contours, key = cv2.contourArea)
            if cv2.contourArea(largest_contour) > 1000:
                box = cv2.boundingRect(largest_contour)
                main_canvas.vectors.insert(4,
                    Rectangle({
                        'upperLeft': (box[0], box[1]),
                        'lowerRight': (box[0] + box[2], box[1] + box[3]),
                    })
                )
                object_box_center = (box[0] + int((box[2] - 1) / 2), box[1] + int((box[3] - 1) / 2))
                main_canvas.vectors.insert(5,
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
                # Proportional tracking:
                panAngle = int(camera.joystick.servos.panAngle - difference['x'] / 50 / 3)
                tiltAngle = int(camera.joystick.servos.tiltAngle + difference['y'] / 50 / 3)

                camera.joystick.servos.set(panAngle, tiltAngle)
    main_canvas.show(frames_count=camera.frames_count)
    
try:
    while True:
        if button.value():
            camera.joystick.servos.tracking = not camera.joystick.servos.tracking
        camera.run(run).mouse(mouse)
except CameraTerminated:
    camera.joystick.servos.reset()
except KeyboardInterrupt:
    print('Okay')