import cv2
import face_recognition as fr
from deepface import DeepFace

imgElon = fr.load_image_file(r'M:\documentos\Projeto IA\jarvis-front\img\bravo.jpg')
imgElon = cv2.cvtColor(imgElon, cv2.COLOR_BGR2RGB)
imgElon = cv2.resize(imgElon, (640, 480))
imgElonTest = fr.load_image_file(r'M:\documentos\Projeto IA\jarvis-front\img\triste.jpg')
imgElonTest = cv2.cvtColor(imgElonTest, cv2.COLOR_BGR2RGB)
imgElonTest = cv2.resize(imgElonTest, (640, 480))

faceLoc = fr.face_locations(imgElon)[0]
cv2.rectangle(imgElon, (faceLoc[3], faceLoc[0]), (faceLoc[1], faceLoc[2]), (0, 255, 0), 2)
cv2.rectangle(imgElonTest, (faceLoc[3], faceLoc[0]), (faceLoc[1], faceLoc[2]), (0, 255, 0), 2)

encodeElon = fr.face_encodings(imgElon)[0]
encodeElonTest = fr.face_encodings(imgElonTest)[0]

comparacao = fr.compare_faces([encodeElon], encodeElonTest)
distancia = fr.face_distance([encodeElon], encodeElonTest)

resultado = DeepFace.analyze(imgElon, actions=['emotion'])
resultado2 = DeepFace.analyze(imgElonTest, actions=['emotion'])

print(resultado[0]['dominant_emotion'])
print(resultado2[0]['dominant_emotion'])
print(comparacao, distancia)

cv2.imshow('Elon', imgElon)
cv2.imshow('Elon Test', imgElonTest)
cv2.waitKey(0)
