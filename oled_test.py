from oled.oled import OLEDDisplay
import sys
width = 128
height = 64

if __name__ == '__main__':
    oled = OLEDDisplay(width, height)

    bouncing_circle = {
        'x': 25,
        'y': 25,
        'delta': {
            'x': 1,
            'y': 1
        },
        'radius': 5,
        'direction': {
            'x': True,
            'y': True
        },
    }

    while True:
        try:
            oled.canvas.draw().ellipse((bouncing_circle['x'] - bouncing_circle['radius'], 
                                        bouncing_circle['y'] - bouncing_circle['radius'], 
                                        bouncing_circle['x']  + bouncing_circle['radius'], 
                                        bouncing_circle['y'] + bouncing_circle['radius']
                                        ),
                                        outline=255,
                                        width=1,
                                        fill=255)

            bouncing_circle['x'] += bouncing_circle['delta']['x']
            bouncing_circle['y'] += bouncing_circle['delta']['y']

            if bouncing_circle['x'] + bouncing_circle['radius'] >= 128 - 1:
                bouncing_circle['direction']['x'] = False
                bouncing_circle['delta']['x'] = -1
            if bouncing_circle['x'] - bouncing_circle['radius'] <= 0:
                bouncing_circle['direction']['x'] = True
                bouncing_circle['delta']['x'] = 1
            if bouncing_circle['y'] + bouncing_circle['radius'] >= 64 - 1:
                bouncing_circle['direction']['y'] = False
                bouncing_circle['delta']['y'] = -1
            if bouncing_circle['y'] - bouncing_circle['radius'] <= 0:
                bouncing_circle['direction']['y'] = True
                bouncing_circle['delta']['y'] = 1

            oled.show()
            oled.new_frame()
        except KeyboardInterrupt:
            oled.clear()
            sys.exit()