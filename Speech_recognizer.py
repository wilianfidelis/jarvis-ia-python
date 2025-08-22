import os
import speech_recognition as sr
import Voice_assistant as va
import subprocess
import WhatsAppMessenger as wp
import Noticias as noticias
from ComparacaoReconhecimentoFacial import ComparacaoReconhecimentoFacial
from Voice_assistant import VoiceAssistant
from Gemini_ai_chat import GeminiAIChat


class SpeechRecognizer:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.voice_assistant = va.VoiceAssistant()
        self.whatsAppMessenger = wp.WhatsAppMessenger()
        self.noticias = noticias.Noticias()
        self.voice_assistant = VoiceAssistant()

    def listen(self):
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source)
            print("Fale alguma coisa (ou diga 'desligar')")
            self.voice_assistant.speak("Como posso te ajudar ?")
            audio = self.recognizer.listen(source)
        return audio

    def recognize(self, audio, language="pt-BR"):
        try:
            text = self.recognizer.recognize_google(audio, language=language)
            if "navegador" in text:
                self.voice_assistant.speak("Abrindo o navegador")
                os.system("start chrome.exe")
                print("Você disse: {}".format(text))
                return text
            elif "calculadora" in text:
                self.voice_assistant.speak("Abrindo a calculadora")
                print("Você disse: {}".format(text))
                os.system("start calc.exe")
                return text
            elif "Paint" in text:
                self.voice_assistant.speak("Abrindo o Paint")
                print("Você disse: {}".format(text))
                os.system("start mspaint.exe")
                return text
            elif "Bloco de notas" in text:
                self.voice_assistant.speak("Abrindo o bloco de notas")
                print("Você disse: {}".format(text))
                os.system("start notepad.exe")
                return text
            elif "Excel" in text:
                self.voice_assistant.speak("Abrindo o Excel")
                print("Você disse: {}".format(text))
                os.system("start Excel.exe")
                return text
            elif "Word" in text:
                self.voice_assistant.speak("Abrindo o Word")
                print("Você disse: {}".format(text))
                os.system("start winword.exe")
                return text
            elif "CMD" in text:
                self.voice_assistant.speak("Abrindo o CMD")
                print("Você disse: {}".format(text))
                os.system("start cmd.exe")
                return text
            elif "Desligar maquina" in text:
                self.voice_assistant.speak("Desligando o sistema. Até logo.")
                print("Você disse: {}".format(text))
                os.system("exit")
                return text
            elif "lol" in text:
                self.voice_assistant.speak("Iniciando o League Of Legends!! Boa diversão")
                print("Você disse: {}".format(text))
                riot_client_path = "C:/Riot Games/Riot Client/RiotClientServices.exe"
                subprocess.Popen([riot_client_path])
                return text
            elif "Enviar mensagem" in text:
                self.voice_assistant.speak("Enviando mensagem de WathsApp")
                print("Você disse: {}".format(text))
                response = self.whatsAppMessenger.enviarMensagem()
                print(response.json())
                return text
            elif "notícias" in text:
                self.voice_assistant.speak("Buscando notícias")
                print("Você disse: {}".format(text))
                respostas = self.noticias.obter_noticias()
                for idx, resposta in enumerate(respostas, start=1):  # start=1 para começar a contagem a partir de 1
                    print(f"{idx}: {resposta}")
                self.voice_assistant.speak(respostas)
                return text
            elif "clima" in text:
                self.voice_assistant.speak("Buscando notícias")
                print("Você disse: {}".format(text))
                respostas = self.noticias.obter_noticias()
                for idx, resposta in enumerate(respostas, start=1):  # start=1 para começar a contagem a partir de 1
                    print(f"{idx}: {resposta}")
                self.voice_assistant.speak(respostas)
                return text
            elif "reconhecer" in text:
                caminho_imagem1 = r'M:\documentos\Projeto IA\jarvis-front\img\bravo.jpg'
                caminho_imagem2 = r'M:\documentos\Projeto IA\jarvis-front\img\triste.jpg'
                comparacao_reconhecimento = ComparacaoReconhecimentoFacial(caminho_imagem1, caminho_imagem2)
                comparacao, distancia = comparacao_reconhecimento.comparar_rostos()
                emocao1, emocao2 = comparacao_reconhecimento.analisar_emocoes()
                print(f"Emoção da primeira imagem: {emocao1}")
                print(f"Emoção da segunda imagem: {emocao2}")
                print(f"Comparação de rostos: {comparacao}, Distância: {distancia}")
                comparacao_reconhecimento.exibir_imagens()
            else:
                print("Você disse: {}".format(text))
                gemini_chat = GeminiAIChat(api_key="AIzaSyCpS1aBtxY5JKysW6XAaTd5kmf9j0q38jU")
                resposta = gemini_chat.send_message(text)
                self.voice_assistant.speak(resposta)
                return text
        except Exception as e:
            print("Não entendi o que você disse. Erro", e)