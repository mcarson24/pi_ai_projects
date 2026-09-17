from fusion_hat.stt import STT
import sys
from fusion_hat.tts import Piper


stt = STT(language='en-us')
tts = Piper()
tts.set_model('en_US-lessac-high')


while True:
    print('Say something and I will repeat after you...')
    command = stt.listen(stream=False)
    tts.say(command)
    print(command)

    if command == 'quit' or command == 'exit':
        sys.exit()

