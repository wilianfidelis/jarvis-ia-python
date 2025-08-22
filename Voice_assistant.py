import pyttsx3


class VoiceAssistant:
    def __init__(self, voice_index=0, rate=140):
        self.engine = pyttsx3.init('sapi5')
        self.set_voice(voice_index)
        self.engine.setProperty('rate', rate)
        self.engine.setProperty('age', 15)
        self.engine.setProperty('pitch', 0.1)
        self.engine.setProperty('volume', 0.7)

    def set_voice(self, voice_index):
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', voices[voice_index].id)
        self.voices = voices

    def speak(self, text):
        self.engine.say(text)
        self.engine.runAndWait()

    def list_voices(self):
        print("\nLista de Vozes - Verifique o número\n")
        for index, voice in enumerate(self.voices):
            print(index, voice.name)
