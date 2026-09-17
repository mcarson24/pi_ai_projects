class CameraTerminated(Exception):
    def __init__(self):
        super().__init__('Camera Terminated')