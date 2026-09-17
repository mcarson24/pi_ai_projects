import cv2

class Canvas():
    def __init__(self, name, width, height, vectors = [], coordinates = [100, 100]):
        self.name = name
        self.width = width
        self.height = height
        self.frame = []
        self.vectors = vectors
        self.coordinates = coordinates
        self.original_vectors_length = len(vectors)
        self.tracking = True
        self.is_being_displayed = False

    def resetVectors(self):
        self.vectors = self.vectors[0 : self.original_vectors_length]

    def attachTo(self, frame, frames_count):
        for vector in self.vectors:
            config = { 'frames_count': frames_count }
            getattr(vector, 'draw')(frame, config, self)

    def show(self, frame = [], moved=False, frames_count=0):
        frame = frame if len(frame) else self.frame

        cv2.namedWindow(self.name, cv2.WINDOW_GUI_NORMAL)
        if not self.is_being_displayed:
            cv2.moveWindow(self.name, self.coordinates[0], self.coordinates[1])
            self.is_being_displayed = True
        if self.is_being_displayed and moved:
            cv2.moveWindow(self.name, self.coordinates[0], self.coordinates[1])

        cv2.resizeWindow(self.name, self.width, self.height)
        self.attachTo(frame, frames_count)
        cv2.imshow(self.name, frame)
        self.resetVectors()