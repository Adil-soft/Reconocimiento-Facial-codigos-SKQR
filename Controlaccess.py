from encodings.utf_8 import decode
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import imutils
import face_recognition
import mediapipe as mp
from face_recognition import face_encodings, compare_faces, face_distance, face_locations
from mediapipe.python.solutions.drawing_utils import *
from pyzbar.pyzbar import decode
import math
import numpy as np
import os
import cv2


# variables:
vivo = False
count = 0
step = 0
# variables del margen de captura de la cara:
offsetx = 20
offsety = 20
precision = 0.5

# Directorio de imagenes:
# imageninfo = cv2.imread("/home/adil/PycharmProjects/pythonProject2/BC/background/fondoinfo.png")
imagemirarfrente = cv2.imread("/home/adil/PycharmProjects/pythonProject2/font/miradefrente.png")
# directorio BASE DE CONOCIMIENTO DE IMAGENES:
bcFases = "/home/adil/PycharmProjects/pythonProject2/BC/rostro"
# herramientas de dibujo de rostro:
mediapipeDraw = mp.solutions.drawing_utils
# configDraw = mediapipeDraw.DrawingSpec(thickness=1, circle_radius=1)
# definir el color de la malla facial:
whiteColor = (255, 255, 255)
configDraw = mediapipeDraw.DrawingSpec(color=whiteColor, thickness=1, circle_radius=1)
# malla facial:
mallaface = mp.solutions.face_mesh
facedetectado = mallaface.FaceMesh(max_num_faces=1)
# deteccion facial:
faceobject = mp.solutions.face_detection
detectorfacial = faceobject.FaceDetection(min_detection_confidence=0.5, model_selection=1)
qr_decoder = cv2.QRCodeDetector()
# variable para controlar direccion de rostro facial
frente = 0
gracias = 0
# variable contador de parpadeo de ojos:
countParpadeo = 0
SKQR = False


def encode_face(listimg):
    listcodedimag = []
    for img in listimg:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        # codifigar la imagen para su procesamiento:
        imagenCodificado = face_recognition.face_encodings(img)[0]
        listcodedimag.append(imagenCodificado)

    return listcodedimag


def cargarimagenes():
    listaimagenes = []

    imglist = os.listdir(bcFases)
    for img in imglist:
        imgbc = cv2.imread(f'{bcFases}/{img}')
        listaimagenes.append(imgbc)

    return listaimagenes


def joseperfil():
    perfil = Toplevel(app)
    perfil.title("PERFIL SCAR APPIAM")
    perfil.geometry("1280x720")
    # datos de persona:
    # fichero = open(datos.txt)
    nombre = "Adil"
    apellido = "Hirchi"
    dni_nie_pasaporte = "x2745268S"
    texto1 = Label(perfil, text=f"BIENVENIDO {nombre}")
    texto1.place(x=580, y=50)
    text2 = Label(perfil, text=f"Apellido: {apellido}")
    text2.place(x=580, y=80)
    text3 = Label(perfil, text=f"ID:{dni_nie_pasaporte}")
    text3.place(x=580, y=100)
    # Label
    # Video
    lblImgUser = Label(perfil)
    lblImgUser.place(x=540, y=120)

    # Imagen
    user = "adil"
    # UserImg = images[PosUserImg]

    # ImgUser = Image.fromarray(UserImg)
    ImgUser = cv2.imread(f"{bcFases}/{user}.jpeg")
    ImgUserdim = cv2.resize(ImgUser, (300, 300))
    ImgUserdim = cv2.cvtColor(ImgUserdim, cv2.COLOR_RGB2BGR)
    ImgUserdim = Image.fromarray(ImgUserdim)
    IMG = ImageTk.PhotoImage(image=ImgUserdim)

    lblImgUser.configure(image=IMG)
    lblImgUser.image = IMG

    perfil.mainloop()


def visualizar():
    global cap, step, frente, gracias, vivo, countParpadeo
    success, frame = cap.read()
    frame = imutils.resize(frame, width=700)
    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    if success is True:
        decoded_objects = decode(frame)
        for obj in decoded_objects:
            SKQR = obj.data.decode('utf-8')
            print("Código QR detectado:", SKQR)
            if SKQR is not False:
                print("skqr")
                #if ScarId(SKQR):
                continue


        # inferencia de la malla facial:
        result = facedetectado.process(frameRGB)
        # las cordenadas:
        px = []
        py = []
        # lista donde almancenar los puntos del grafo de la malla facial:
        lista = []
        if not result.multi_face_landmarks:
            pass
        else:
            for face in result.multi_face_landmarks:
                mediapipeDraw.draw_landmarks(frame, face, mallaface.FACE_CONNECTIONS, configDraw, configDraw)
                # recorrer los puntos de la malla facial:
                for id, points in enumerate(face.landmark):
                    # informacion de la imagen en puntos:
                    altura, ancho, c = frame.shape
                    # determinar las coordenadas:
                    x, y = int(points.x * ancho), int(points.y * altura)
                    # agregar los puntos a la lista:
                    lista.append([id, x, y])
                    # comprobar que la lista contiene todos los puntos del grafo de la malla facial:
                    if len(lista) == 468:
                        # clacular la lonjitud de apertura del ojo derecho:
                        xd1, yd1 = lista[145][1:]
                        xd2, yd2 = lista[159][1:]
                        print(xd1, yd1)
                        print(xd2, yd2)
                        longitudHipotenusaOjoDerecho = math.hypot(xd2 - xd1, yd2 - yd1)
                        cv2.circle(frame, (xd1, yd1), 2, (255, 0, 0), cv2.FILLED)
                        cv2.circle(frame, (xd2, yd2), 2, (255, 0, 0), cv2.FILLED)
                        # calcular la longitud de apertura, cierre del ojo izquierdo:
                        xi1, yi1 = lista[374][1:]
                        xi2, yi2 = lista[386][1:]
                        print(xi1, yi1)
                        print(xi2, yi2)
                        longitudHipotenusaOjoIzquierdo = math.hypot(xi2 - xi1, yi2 - yi1)
                        cv2.circle(frame, (xi1, yi1), 2, (255, 0, 0), cv2.FILLED)
                        cv2.circle(frame, (xi2, yi2), 2, (255, 0, 0), cv2.FILLED)

                        # sien derecho: (equivalente al punto extremo derecho encima de la oreja)
                        xsd, ysd = lista[139][1:]
                        # sien izquierdo:(equivalente al punto extremo izquierdo encima de la oreja)
                        xsi, ysi = lista[368][1:]
                        cv2.circle(frame, (xsd, ysd), 2, (255, 0, 0), cv2.FILLED)
                        cv2.circle(frame, (xsi, ysi), 2, (255, 0, 0), cv2.FILLED)
                        # cejas derechas:
                        xcd, ycd = lista[70][1:]
                        # cejas izquierda:
                        xci, yci = lista[300][1:]
                        cv2.circle(frame, (xcd, ycd), 2, (255, 0, 0), cv2.FILLED)
                        cv2.circle(frame, (xci, yci), 2, (255, 0, 0), cv2.FILLED)
                        # detectar el rostro facial de la persona:
                        faces = detectorfacial.process(frameRGB)
                        # detectar la localizacion de la cara :
                        faceloc = face_locations(frameRGB)
                        if faceloc is not None:
                            for facelocation in faceloc:
                                top, right, bottom, left = facelocation
                                offsetalt = (offsety / 100)
                                bottom = bottom + 2
                                top = top - 45
                                cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                                altoinfo, anchoinfo, rest = imageninfo.shape
                                frame[25:25 + altoinfo, 20:20 + anchoinfo] = imageninfo

                                # comprobar direccion de mirada facial:
                                if xcd > xsd and xci < xsi:
                                    if frente == 1:
                                        t = "Muchas Gracias."
                                        gracias = 1
                                        cv2.putText(frame, t, (140, 140), cv2.FONT_HERSHEY_COMPLEX, 0.5,
                                                    (255, 255, 255), 1)
                                    if gracias == 1:
                                        t = ""

                                        texto = ["Por favor, vamos a comprobar", "si Usted es vivo",
                                                 "Parpadea tus ojos"]
                                        posy1 = 80
                                        posx1 = 30
                                        for t in texto:
                                            cv2.putText(frame, t, (posx1, posy1), cv2.FONT_HERSHEY_COMPLEX, 0.5,
                                                        (255, 255, 255), 1)
                                            posy1 = posy1 + 20
                                            posx1 = posx1 + 20

                                        if longitudHipotenusaOjoDerecho <= 10 and longitudHipotenusaOjoIzquierdo <= 10 \
                                                and vivo is False:
                                            print("es un ser vivo")
                                            countParpadeo += 1
                                            print(countParpadeo)
                                            vivo = True

                                        elif countParpadeo <= 1 and vivo is True:
                                            vivo = False

                                        elif vivo is True and countParpadeo >= 2:
                                            print("hola mundo")
                                            # detector facial:
                                            img = cargarimagenes()
                                            imgCoded = encode_face(img)
                                            # print(imgCoded)
                                            # codificar la captura facial:
                                            faceEncoded = face_recognition.face_encodings(frame, faceloc)
                                            for fcoded, floc in zip(faceEncoded, faceloc):
                                                # comparar:
                                                # print("comparar")
                                                equiparar = face_recognition.compare_faces(imgCoded, fcoded)
                                                identicidad = face_recognition.face_distance(faceEncoded, fcoded)
                                                m = np.argmin(identicidad)
                                                if equiparar[m]:
                                                    print("exito")

                                                else:
                                                    print("desconocido")

                                else:
                                    texto = ["Porfavor, Mirar De Frente", "la Camara."]
                                    frente = 1
                                    posy = 80
                                    posx = 30
                                    for t in texto:
                                        cv2.putText(frame, t, (posx, posy), cv2.FONT_HERSHEY_COMPLEX, 0.5,
                                                    (255, 255, 255), 1)
                                        posy = posy + 20
                                        posx = posx + 20

        im = Image.fromarray(frame)
        imagetk = ImageTk.PhotoImage(image=im)
        labelVideo.configure(image=imagetk)
        labelVideo.image = imagetk
        # caras = face_recognition.face_locations(frame)
        # encodings_caras = face_recognition.face_encodings(frame, caras)
        labelVideo.after(1, visualizar)

    else:
        cap.release()


def finalizar():
    global cap
    cap.release()
    app.quit()


app = Tk()
app.title("Sistema de Control de Acceso Con Intleigencia Bimodal")
#cargar imagen de fondo:
fondo = cv2.imread(filename=f'/home/adil/PycharmProjects/pythonProject2/BC/background/fondofacqr.png')
background = cv2.resize(fondo, (700, 400))
background = cv2.cvtColor(background, cv2.COLOR_BGR2RGB)
backdim = Image.fromarray(background)
fondoimag = ImageTk.PhotoImage(image=backdim)
back = Label(app, image=fondoimag)
back.place(x=0, y=0, relwidth=1, relheight=1)
app.geometry("700x400")
#fijar las dimensiones de la app:
app.resizable(False, False)
labelVideo = Label(app)
labelVideo.pack(pady=20)
cap = cv2.VideoCapture(0)
lbfacial = Label(app, text="SCAR FACIAL", relief=RAISED, background="blue", font=("serife", 18))
lbfacial.place(x=140, y=209)
lband = Label(app, text="&", relief=RAISED, background="blue", font=("serife", 18))
lband.place(x=360, y=209)
lbqr= Label(app, text="SCAR SKQR", relief=RAISED, background="blue", font=("serife", 18))
lbqr.place(x=450, y=209)
fr = Frame(app, relief=RAISED, borderwidth=10, border=10, bg="blue")
fr.place(x=160, y=250)
btnact = Button(fr, text="Control de Acceso Bimodal", command=visualizar, font=("serif", 20))
btnact.grid(row=0, column=0, sticky="ew")
btnfin = Button(fr, text="Finalizar", command=finalizar, font=("serif", 20))
btnfin.grid(row=1, column=0, sticky="ew")
app.mainloop()
