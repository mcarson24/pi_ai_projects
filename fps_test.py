import cv2
import time
from picamera2 import Picamera2

camera = Picamera2()
    
camera.preview_configuration.main.size = ( 1280, 720 )
camera.preview_configuration.main.format = "RGB888"
camera.preview_configuration.align()
camera.configure("preview")

camera.start()
name = 'FPS Test'
start = time.perf_counter()
while True:
    frames = round(1 / (time.perf_counter() - start), 1)
    start = time.perf_counter()
    frame = camera.capture_array()

    cv2.putText(frame, str(frames), (25, 25), cv2.FONT_HERSHEY_COMPLEX, .8, (0, 255, 0), 1)
    cv2.imshow(name, frame)
    cv2.moveWindow(name, 50, 200)

    if cv2.waitKey(1) == ord('q'):
        cv2.destroyAllWindows()
        break
