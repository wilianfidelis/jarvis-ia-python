from Voice_assistant import VoiceAssistant
from Speech_recognizer import SpeechRecognizer


def main():
    assistente_falante = True
    ligar_microfone = True
    voice_assistant = VoiceAssistant()
    recognizer = SpeechRecognizer()

    if assistente_falante:
        # voice_assistant.list_voices()
        voz = 4  # Altere para o índice da voz desejada
        voice_assistant.set_voice(voz)

    def apresentacao():
        if assistente_falante:
            print("# Bem Vindo Senhor a GEMINI AI #")
            print("###   Digite ou fale 'desligar' para encerrar a IA   ###\n")
            voice_assistant.speak("Iniciando o Sistema")
            voice_assistant.speak("Sistema 100 porcento carregado e operando")

    apresentacao()

    while True:
        if ligar_microfone:
            audio = recognizer.listen()
            texto = recognizer.recognize(audio)
        else:
            texto = input("Escreva sua mensagem (ou #sair): ")
        # Parar IA
        if texto == "desligar":
            break

    print("Encerrando Chat")
    voice_assistant.speak("Sistema Encerrado, até logo")


if __name__ == '__main__':
    main()
