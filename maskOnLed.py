from Camera import *
import mediapipe as mp
from oled.oled import OLEDDisplay
import numpy as np
camera = Camera(1)
oled = OLEDDisplay(128, 64)
faceMesh = mp.solutions.face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=.5,
    min_tracking_confidence=.5
)

def run(camera):
    frame = camera.cam.capture_array()
    small = cv2.resize(frame.copy(), (128, 64))
    
    face_mesh = faceMesh.process(cv2.cvtColor(small, cv2.COLOR_BGR2RGB))

    if face_mesh.multi_face_landmarks:
        points = []
        for point in face_mesh.multi_face_landmarks[0].landmark:
            x = point.x * oled.width
            y = point.y * oled.height
            oled.canvas.draw().point((x, y), fill=255)
            points.append((x, y))
        list(map(lambda line: oled.canvas.draw().line(
                (points[line[0]], points[line[1]]), fill=255, width=1
            ), mp.solutions.face_mesh.FACEMESH_CONTOURS))
        oled.show()
        oled.new_frame()
    else:
        oled.clear()
    camera.canvases[0].frame = frame
    camera.canvases[0].show(frames_count=camera.frames_count)

try:
    camera.joystick.servos.set(-25, -15)
    while True:
        camera.run(run)
except CameraTerminated:
    camera.joystick.servos.reset()
    oled.clear()