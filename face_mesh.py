from Camera import *
from objects.Objects import Circle, FPSDisplay
from Drawer import *
import mediapipe as mp
import config

INITIAL_WIDTH=1280
INITIAL_HEIGHT=720
WEBCAM=config.CAMS['WEBCAM']

camera = Camera(1, [
    Canvas('Face', INITIAL_WIDTH, INITIAL_HEIGHT, [FPSDisplay()]),
    Canvas('Face Mesh', int(INITIAL_WIDTH / 2), int(INITIAL_HEIGHT / 2), coordinates=[100 + INITIAL_WIDTH, 100])
])

webCam = cv2.VideoCapture(WEBCAM)
webCam.set(cv2.CAP_PROP_FRAME_WIDTH, INITIAL_WIDTH / 2)
webCam.set(cv2.CAP_PROP_FRAME_HEIGHT, INITIAL_HEIGHT / 2)
webCam.set(cv2.CAP_PROP_FPS, 30)

faceMesh = mp.solutions.face_mesh.FaceMesh(
    max_num_faces=2,
    refine_landmarks=True,
    min_detection_confidence=.8,
    min_tracking_confidence=.5
)
def run(camera):
    camera.canvases[0].frame = camera.cam.capture_array()
    _, camera.canvases[1].frame = webCam.read()

    face_mesh = faceMesh.process(cv2.cvtColor(camera.canvases[0].frame, cv2.COLOR_BGR2RGB))

    if face_mesh.multi_face_landmarks:
        draw = Drawer()
        for face in face_mesh.multi_face_landmarks:
            draw('tesselation', camera.canvases[1].frame, face, color=(175,225,225), thickness=1)
            draw('contours', camera.canvases[1].frame, face, color=(0,255,0), thickness=3)
            draw('ireses', camera.canvases[1].frame, face, color=(150,150,0), thickness=5)
            draw('tesselation', camera.canvases[0].frame, face, color=(0,0,0), thickness=1)
       
    camera.canvases[0].show(frames_count=camera.frames_count)
    camera.canvases[1].show()
try:
    camera.joystick.servos.set(-20, -20)
    while True:
        camera.run(run)
except CameraTerminated:
    camera.joystick.servos.reset()