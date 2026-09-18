import mediapipe as mp

class Drawer:
    def __init__(self):
        self.drawer = mp.solutions.drawing_utils
        self.mesh = mp.solutions.face_mesh

        self.available_connections = {
            'tesselation': self.mesh.FACEMESH_TESSELATION,
            'contours': self.mesh.FACEMESH_CONTOURS,
            'ireses': self.mesh.FACEMESH_IRISES,
            'lips': self.mesh.FACEMESH_LIPS
        }

    def __call__(self, connections, frame, landmark_list, **kwargs):
        self.drawer.draw_landmarks(
            image=frame,
            landmark_list=landmark_list,
            connections=self.available_connections[connections],
            landmark_drawing_spec=None,
            connection_drawing_spec=self.drawer.DrawingSpec(**kwargs)
        )
