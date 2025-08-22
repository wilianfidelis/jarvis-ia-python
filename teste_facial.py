from ComparacaoReconhecimentoFacial import ComparacaoReconhecimentoFacial

if __name__ == "__main__":
    caminho_imagem1 = r'M:\documentos\Projeto IA\jarvis-front\img\bravo.jpg'
    caminho_imagem2 = r'M:\documentos\Projeto IA\jarvis-front\img\triste.jpg'

    comparacao_reconhecimento = ComparacaoReconhecimentoFacial(caminho_imagem1, caminho_imagem2)

    comparacao, distancia = comparacao_reconhecimento.comparar_rostos()
    emocao1, emocao2 = comparacao_reconhecimento.analisar_emocoes()

    print(f"Emoção da primeira imagem: {emocao1}")
    print(f"Emoção da segunda imagem: {emocao2}")
    print(f"Comparação de rostos: {comparacao}, Distância: {distancia}")

    comparacao_reconhecimento.reconhecimento1.exibir_imagem()
    comparacao_reconhecimento.reconhecimento2.exibir_imagem()