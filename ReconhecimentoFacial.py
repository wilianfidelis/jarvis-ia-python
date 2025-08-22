import cv2
import face_recognition as fr
from deepface import DeepFace


class ReconhecimentoFacial:
    def __init__(self, caminho_imagem):
        self.caminho_imagem = caminho_imagem
        self.imagem = None
        self.imagem_codificada = None
        self.localizacao_rosto = None

    def carregar_imagem(self):
        self.imagem = fr.load_image_file(self.caminho_imagem)
        self.imagem = cv2.cvtColor(self.imagem, cv2.COLOR_BGR2RGB)
        self.imagem = cv2.resize(self.imagem, (640, 480))

    def detectar_rosto(self):
        self.localizacao_rosto = fr.face_locations(self.imagem)[0]
        cv2.rectangle(self.imagem, (self.localizacao_rosto[3], self.localizacao_rosto[0]),
                      (self.localizacao_rosto[1], self.localizacao_rosto[2]), (0, 255, 0), 2)

    def codificar_rosto(self):
        self.imagem_codificada = fr.face_encodings(self.imagem)[0]

    def analisar_emocao(self):
        resultado = DeepFace.analyze(self.imagem, actions=['emotion'])
        return resultado[0]['dominant_emotion']

    def exibir_imagem(self):
        cv2.imshow('Imagem com Rosto', self.imagem)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
