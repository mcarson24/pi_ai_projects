from Camera import *
import mediapipe as mp
import config
from objects.Canvas import *
from objects.Objects import Circle, Text
from Drawer import *
import math 
import operator

INITIAL_WIDTH=1280
INITIAL_HEIGHT=720

camera = Camera(config.CAMS['PICAM'],[
    Canvas('Main', INITIAL_WIDTH, INITIAL_HEIGHT, [FPSDisplay()]),
])

faceMesh = mp.solutions.face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=.5,
    min_tracking_confidence=.5
)

class Emotion:
    def __init__(self, operator, function, bound, statement):
        self.operator = operator
        self.function = function
        self.bound = bound
        self.statement = statement

face_points = {
    'left_eyebrow_peak': 282,
    'right_eyebrow_peak': 52,
    'left_eye_upper': 386,
    'left_eye_lower': 373,
    'left_eye_inner': 362,  
    'left_eye_center': 473,
    'right_eye_upper': 159,
    'right_eye_lower': 144,
    'right_eye_inner': 133,   
    'right_eye_center': 468,
    'mouth_left': 291,  
    'mouth_right': 61,  
    'upper_lip': 13,      
    'lower_lip': 14,     
    'face_top': 10,
    'face_bottom': 152,
    'nose_tip': 4,
    'right_cheek': 234,
    'left_cheek': 454
}

def face_height(points):
    return points[face_points['face_bottom']][1] - points[face_points['face_top']][1]

def face_width(points):
    return math.dist(points[face_points['left_cheek']], points[face_points['right_cheek']])

def eyebrow_height(points):
    left_height = math.dist(points[face_points['left_eyebrow_peak']], points[face_points['left_eye_center']]) / face_height(points) * 100
    right_height = math.dist(points[face_points['right_eyebrow_peak']], points[face_points['right_eye_center']]) /  face_height(points) * 100
    return (left_height + right_height) / 2

def mouth_height(points):
    return math.dist(points[face_points['lower_lip']], points[face_points['upper_lip']])

def mouth_width(points):
    return math.dist(points[face_points['mouth_left']], points[face_points['mouth_right']]) / face_width(points)

emotions = {
    'smile': Emotion(operator.gt, mouth_width, .38, 'Happy'),
    'surprise': Emotion(operator.gt, eyebrow_height, 16, 'Surprised')
}

def getEmotions(points):
    currentEmotions = []
    for e in emotions:
       emotion = emotions[e]
       if emotion.operator(emotion.function(points), emotion.bound):
           currentEmotions.append(emotion)
    return currentEmotions

def run(camera):
    camera.canvases[0].frame = camera.cam.capture_array()

    results = faceMesh.process(cv2.cvtColor(camera.canvases[0].frame, cv2.COLOR_BGR2RGB))

    # The distances (eyebrow height, mouth width, mouth height) can be measured as a fraction of the width or height of the face.
    if results.multi_face_landmarks:
        points = []
        for landmark in results.multi_face_landmarks[0].landmark:
            points.append((landmark.x *INITIAL_WIDTH, landmark.y * INITIAL_HEIGHT))

        for i, point in enumerate(points):
            if i in face_points.values():
                camera.canvases[0].vectors.append(
                    Text({
                        'text': str(i),
                        'start': (int(point[0]), int(point[1])),
                        'fontScale': .85
                    })
                )
        emotions = getEmotions(points)
        if len(emotions):
            for emotion in emotions:
                print(emotion.statement)
        else:
            print('Neutral')
    camera.canvases[0].show(frames_count=camera.frames_count)
try:
    camera.joystick.servos.set(-20, -20)
    while True:
        camera.run(run)
except CameraTerminated:
    camera.joystick.servos.reset()