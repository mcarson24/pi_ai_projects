import mediapipe as mp

class Drawer:
    drawer = mp.solutions.drawing_utils
    mesh = mp.solutions.face_mesh

    connections = {
        'tesselation': mesh.FACEMESH_TESSELATION,
        'contours': mesh.FACEMESH_CONTOURS,
        'ireses': mesh.FACEMESH_IRISES
    }

    @classmethod
    def draw(cls, connections, frame, landmark_list, **kwargs):
        cls.drawer.draw_landmarks(
            image=frame,
            landmark_list=landmark_list,
            connections=cls.connections[connections],
            landmark_drawing_spec=None,
            connection_drawing_spec=cls.drawer.DrawingSpec(**kwargs)
        )
