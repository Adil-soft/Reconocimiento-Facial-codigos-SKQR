import cv2
from PIL import Image, ImageDraw, ImageFont
import numpy as np


def agregar_texto(imagen, texto, posicion, fuente, color=(0, 0, 0)):
    pil_image = Image.fromarray(imagen)
    draw = ImageDraw.Draw(pil_image)
    draw.text(posicion, texto, font=fuente, fill=color)
    return np.array(pil_image)


# Crear un objeto de captura de cámara (asegúrate de tener una cámara conectada)
cap = cv2.VideoCapture(0)

# Especificar la fuente que incluye caracteres acentuados
font_path = "/home/adil/PycharmProjects/pythonProject2/fontespañol/fontespañol.ttf"  # Reemplaza con la ruta de tu fuente TrueType (TTF)
font_size = 20
font_color = (0, 0, 0)
font_with_accents = ImageFont.truetype(font_path, font_size)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Agregar texto con acentos al frame
    texto_con_acentos = "ÁÉÍÓÚáéíóú"
    frame = agregar_texto(frame, texto_con_acentos, (50, 50), font_with_accents, font_color)

    # Mostrar el frame
    cv2.imshow("Frame con Texto", frame)

    # Salir del bucle cuando se presiona 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Liberar recursos
cap.release()
cv2.destroyAllWindows()
