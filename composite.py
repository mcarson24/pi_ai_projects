from Camera import *
from objects.Objects import Circle, FPSDisplay
from Drawer import *
import mediapipe as mp
import config
from oled.oled import OLEDDisplay

INITIAL_WIDTH=1280
INITIAL_HEIGHT=720
WEBCAM=config.CAMS['WEBCAM']
BAR_HEIGHT=26

camera = Camera(1, [
    Canvas('Composite', INITIAL_WIDTH, INITIAL_HEIGHT),
    Canvas('Layer - Mesh', int(INITIAL_WIDTH / 4), int(INITIAL_HEIGHT / 4), coordinates=[100 + INITIAL_WIDTH, 100]),
    Canvas('Layer - Grey', int(INITIAL_WIDTH / 4), int(INITIAL_HEIGHT / 4), coordinates=[100 + INITIAL_WIDTH, 100 + BAR_HEIGHT + int(INITIAL_HEIGHT / 4)]),
    Canvas('Layer - Mask', int(INITIAL_WIDTH / 4), int(INITIAL_HEIGHT / 4), coordinates=[100 + INITIAL_WIDTH, 100 + (BAR_HEIGHT * 2) + int(INITIAL_HEIGHT / 4) * 2]),
    Canvas('Layer - Inverse', int(INITIAL_WIDTH / 4), int(INITIAL_HEIGHT / 4), coordinates=[100 + (INITIAL_WIDTH + int(INITIAL_WIDTH / 4)), 100]),
    Canvas('Layer - Bedroom', int(INITIAL_WIDTH / 4), int(INITIAL_HEIGHT / 4), coordinates=[100 + (INITIAL_WIDTH + int(INITIAL_WIDTH / 4)), 100 + BAR_HEIGHT + int(INITIAL_HEIGHT / 4)]),
    Canvas('Layer - Mesh Foreground', int(INITIAL_WIDTH / 4), int(INITIAL_HEIGHT / 4), coordinates=[100 + (INITIAL_WIDTH + int(INITIAL_WIDTH / 4)), 100 + (BAR_HEIGHT * 2) + int(INITIAL_HEIGHT / 4) * 2]),
    Canvas('Raspberry Pi Camera', INITIAL_WIDTH, INITIAL_HEIGHT, [FPSDisplay()], coordinates=[2560 - (INITIAL_WIDTH + 50), 1440 - (INITIAL_HEIGHT + 50)])
])

webCam = cv2.VideoCapture(WEBCAM)
webCam.set(cv2.CAP_PROP_FRAME_WIDTH, INITIAL_WIDTH)
webCam.set(cv2.CAP_PROP_FRAME_HEIGHT, INITIAL_HEIGHT)
webCam.set(cv2.CAP_PROP_FPS, 30)
oled = OLEDDisplay(128, 64)
faceMesh = mp.solutions.face_mesh.FaceMesh(
    max_num_faces=2,
    refine_landmarks=True,
    min_detection_confidence=.8,
    min_tracking_confidence=.5
)
def run(camera):
    main_frame = camera.cam.capture_array()
    mesh_frame = main_frame.copy()
    mesh_frame[0:INITIAL_HEIGHT - 1,0:INITIAL_WIDTH - 1] = [255, 255, 255]
    camera.canvases[1].frame = mesh_frame
    _, camera.canvases[5].frame = webCam.read()
    camera.canvases[7].frame = main_frame

    face_mesh = faceMesh.process(cv2.cvtColor(main_frame, cv2.COLOR_BGR2RGB))

    oled_frame = cv2.resize(main_frame, (128, 64))
    oled_frame[0:128-1,0:64-1] = [0, 0, 0]
    
    if face_mesh.multi_face_landmarks:
        draw = Drawer()
        for face in face_mesh.multi_face_landmarks:
            draw('tesselation', mesh_frame, face, color=(0,180,180), thickness=1)
            draw('contours', mesh_frame, face, color=(255, 0, 255), thickness=3)
            draw('ireses', mesh_frame, face, color=(150,150,0), circle_radius=5)

        # print(face_mesh.multi_face_landmarks[0].landmark)
        # for point in face_mesh.multi_face_landmarks[0].landmark:
        #     print(int(point.x * 128), int(point.y * 64))
        #     oled.canvas.draw().point(((int(point.x * 128)), int(point.y * 64)), fill=255)
        # oled.show()
        # oled.new_frame()

    grey_frame = cv2.cvtColor(mesh_frame, cv2.COLOR_BGR2GRAY)
    camera.canvases[2].frame = grey_frame

    _, mask_frame = cv2.threshold(grey_frame, 250, 255, cv2.THRESH_BINARY)  
    camera.canvases[3].frame = mask_frame
    camera.canvases[4].frame = cv2.bitwise_not(camera.canvases[3].frame)
    
    camera.canvases[5].frame = cv2.bitwise_and(camera.canvases[5].frame, camera.canvases[5].frame, mask=mask_frame)
    camera.canvases[6].frame = cv2.bitwise_and(camera.canvases[1].frame, camera.canvases[1].frame, mask=camera.canvases[4].frame)
    camera.canvases[0].frame = cv2.add(camera.canvases[5].frame, camera.canvases[6].frame)
    for canvas in camera.canvases:
        canvas.show(frames_count=camera.frames_count)

try:
    camera.joystick.servos.set(-20, -20)
    while True:
        camera.run(run)
except CameraTerminated:
    camera.joystick.servos.reset()
    oled.clear()