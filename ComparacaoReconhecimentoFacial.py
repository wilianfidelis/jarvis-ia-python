import face_recognition as fr

from ReconhecimentoFacial import ReconhecimentoFacial


class ComparacaoReconhecimentoFacial:
    def __init__(self, caminho_imagem1, caminho_imagem2):
        self.reconhecimento1 = ReconhecimentoFacial(caminho_imagem1)
        self.reconhecimento2 = ReconhecimentoFacial(caminho_imagem2)

    def comparar_rostos(self):
        self.reconhecimento1.carregar_imagem()
        self.reconhecimento1.detectar_rosto()
        self.reconhecimento1.codificar_rosto()

        self.reconhecimento2.carregar_imagem()
        self.reconhecimento2.detectar_rosto()
        self.reconhecimento2.codificar_rosto()

        comparacao = fr.compare_faces([self.reconhecimento1.imagem_codificada],
                                      self.reconhecimento2.imagem_codificada)
        distancia = fr.face_distance([self.reconhecimento1.imagem_codificada],
                                     self.reconhecimento2.imagem_codificada)

        return comparacao, distancia

    def analisar_emocoes(self):
        emocao1 = self.reconhecimento1.analisar_emocao()
        emocao2 = self.reconhecimento2.analisar_emocao()
        return emocao1, emocao2

    def exibir_imagens(self):
        self.reconhecimento1.exibir_imagem()
        self.reconhecimento2.exibir_imagem()