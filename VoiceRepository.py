from fusion_hat.tts import Piper
import re

class VoiceRepository:
    def __init__(self, language):
        self.tts = Piper()
        self.language = language
        self.voices = []

        self.list()
        
    def set_language(self, language):
        self.language = language
        return self
    
    def english(self):
        self.set_language('en_US')
        return self
     
    def all(self, language = ''):
        if (language):
            values = self.tts.available_models(language).values()
            models = []
            for model in values:
                for variant in model:
                    models.append(variant)
        else:
            models = self.tts.available_models()

        return models
    
    def list(self):
        models = self.all(self.language)
        for voice in models:
            entry = {
                'name': voice,
                'speakable_name': self.cleanname(voice)
            }

            self.voices.append(entry)
        return self.voices
    
    def cleanname(self, search):
        
        result = re.findall('-\w+', search, flags = re.IGNORECASE)
        
        # Remove leading dashes
        name = ''.join(result).split('-')

        return ' '.join(name).strip()