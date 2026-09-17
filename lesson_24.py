import Camera
from objects.Canvas import Canvas
from objects.Objects import Text
from PWMPin import PWMPin
camera = Camera.Camera()
leds = {
    'red':      PWMPin(5),
    'green':    PWMPin(6),
    'blue':     PWMPin(7)
}

def mouseAction(camera, event, x, y, flags, params):
    leds['red'].pulse(camera.frame[y,x][2] / 255 * 100)
    leds['green'].pulse(int((camera.frame[y,x][1] / 255 * 100) / 2))
    leds['blue'].pulse(int((camera.frame[y,x][0] / 255 * 100) / 4))
    
    text = f"Event: {event} ({x},{y} {camera.frame[y,x]})"
    for canvas in camera.canvases:
        canvas.vectors.insert(canvas.original_vectors_length,
            Text({ 
                'text': text,
                'start': (int((canvas.width - 1) * .03), int((canvas.height -1 ) * .12)),
                'color': [255, 0, 255],
                'fontScale': canvas.height * .0005,
                'fontThickness': int(canvas.height / 600)
            })
        )
        canvas.vectors = canvas.vectors[0:canvas.original_vectors_length + 1]

try:
    while True:
        camera.run().mouse(mouseAction)  
except Camera.CameraTerminated:
    for led in leds.values():
        led.off()