from Camera import *
import mediapipe as mp
import config
from objects.Objects import Text
from Drawer import *

INITIAL_WIDTH=1280
INITIAL_HEIGHT=720

camera = Camera(config.CAMS['PICAM'])

faceMesh = mp.solutions.face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=.5,
    min_tracking_confidence=.5
)

face_points = {
    'left_eyebrow_peak': 282,
    'right_eyebrow_peak': 52,
    'left_eye_upper': 386,
    'left_eye_lower': 373,
    'left_eye_inner': 362,  # Inner corner of left eye
    'left_eye_center': 473,
    'right_eye_upper': 159,
    'right_eye_lower': 144,
    'right_eye_inner': 133,  # Inner corner of right eye
    'right_eye_center': 468,
    'mouth_left': 291,  # Left corner of mouth
    'mouth_right': 61,  # Right corner of mouth
    'upper_lip': 13,  # Upper lip center
    'lower_lip': 14,  # Lower lip center
}
def eyebrow_raise(points):
    return  points[face_points['left_eye_center']][1] - points[face_points['left_eyebrow_peak']][1]

def run(camera):
    camera.canvases[0].frame = camera.cam.capture_array()

    results = faceMesh.process(cv2.cvtColor(camera.canvases[0].frame, cv2.COLOR_BGR2RGB))

    if results.multi_face_landmarks:
        draw = Drawer()
        points = []
        # draw('tesselation', camera.canvases[0].frame, results.multi_face_landmarks[0])
        for landmark in results.multi_face_landmarks[0].landmark:
            points.append((landmark.x * INITIAL_WIDTH, landmark.y * INITIAL_HEIGHT))
        print(face_points.values())

        for i, point in enumerate(points):
            if i in face_points.values():
                camera.canvases[0].vectors.append(
                    Text({
                        'text': str(i),
                        'start': (int(point[0]), int(point[1])),
                        'fontScale': .85
                    })
                )
        # print((points[52][0] * INITIAL_WIDTH, points[52][1] * INITIAL_HEIGHT), (points[282][0] * INITIAL_WIDTH, points[282][1] * INITIAL_HEIGHT))
        # print(eyebrow_raise(points))
    camera.canvases[0].show(frames_count=camera.frames_count)

try:
    camera.joystick.servos.set(-20, -20)
    while True:
        camera.run(run)
except CameraTerminated:
    camera.joystick.servos.reset()
    pass