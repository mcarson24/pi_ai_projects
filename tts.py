from VoiceRepository import VoiceRepository

vr = VoiceRepository('en_US') 

finalists = [
    'en_US-kusal-medium',
    'en_US-ryan-low', 
    'en_US-ryan-medium', 
    'en_US-ryan-high', 
    'en_US-lessac-low', 
    'en_US-lessac-medium', 
    'en_US-lessac-high'
]

def find_voices(needles):
    matches = []
    for needle in needles:
        result = next(filter(lambda voice: voice['name'] == needle, vr.voices))
        if result is not None:
            matches.append(result)
    return matches


def speak(voices):
    if not len(voices):
        print('No voices found.')
        raise('No voices found.')

    for voice in voices:
        vr.tts.set_model(voice['name'])
        print(f"{voice['name']} is speaking.")
        vr.tts.say(voice['speakable_name'])
        vr.tts.say('Why is a school teacher in space, question?', stream = False)

speak(find_voices(finalists))
