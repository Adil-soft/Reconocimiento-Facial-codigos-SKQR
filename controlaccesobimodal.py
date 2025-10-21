# -*- coding: utf-8 -*-
fontpathespanol = "/home/adil/PycharmProjects/pythonProject2/fontespañol/fontespañol.ttf"
urlskqr = "https://adilappiam.000webhostapp.com/scar/rest/update.php"
import threading
import random
import time
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import cv2
import mediapipe as mp
import imutils
import pygame
from PIL import Image, ImageTk, ImageFont, ImageDraw
import numpy as np
import math
import os
import datetime
import requests
from gtts import gTTS
import matplotlib.pyplot as mpt
import collections
from collections import deque
import matplotlib.animation as animation
import matplotlib.pyplot as pymatplot
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (FigureCanvasTkAgg,
                                               NavigationToolbar2Tk)
import face_recognition as fr
import dlib
import json
from alerta import Alert
import playsound
from profiljson import ScarId
from registroaccesotk import RegistroAcceso, leerdatos
import pyzbar.pyzbar as pycode

# definir umbral de parpadeos:
umbralOjos = 0.26
# variables globales:
count = 0
parpadeoCount = 0
testparpadeo = False
# herramientos de dibujo de mascara Facial:
mpDraw = mp.solutions.drawing_utils
whiteColor = (255, 255, 255)
configDraw = mpDraw.DrawingSpec(color=whiteColor, thickness=1, circle_radius=1)
ConfigDraw = mpDraw.DrawingSpec(thickness=1, circle_radius=1)
# definir un objeto de mascara facial:
FaceMascObject = mp.solutions.face_mesh
FaceMascara = FaceMascObject.FaceMesh(max_num_faces=1)
# definir la precsion del umbral:
# Umbral
confLimiteUmbral = 0.5
blurThreshold = 15
# ajuste del amrgen de patalla de captura facial:
ajustex = 30
ajustey = 20

# detector Facial:
faceDetectObject = mp.solutions.face_detection
DetectFace = faceDetectObject.FaceDetection(min_detection_confidence=0.5, model_selection=1)

# agente artificial fondo:
agenteinfo = cv2.imread(filename=f'/home/adil/PycharmProjects/pythonProject2/BC/background/agente.png')

# lista de imagenes de la base de conocimientos:
bcImagenes = os.listdir("/home/adil/PycharmProjects/pythonProject2/BC/rostro")
# paso detector de direccion de vista de la persona:
enfrente = 0
texto = " "
# control de pasos para la captura facial:
controlFase = 0

# Generar voz del agente SCAR:
testvivo = "/home/adil/PycharmProjects/pythonProject2/alertvoice/testvivo.mp3"
testFrente = "/home/adil/PycharmProjects/pythonProject2/alertvoice/mirarEnfrente.mp3"
# url del archivo json:
jsonfile = "/home/adil/PycharmProjects/pythonProject2/personaDatatext.json"

# obtener informacion de localizacion: API INFO LOCALIZATION:
ip = requests.get('https://api64.ipify.org?format=json').json()['ip']
local = requests.get('https://ipinfo.io')
localization = local.json()
# variables globales de grafica del moviminento de ojos:
linea = []
eyePointsMove = deque(maxlen=50)
bc = []
FaceCode = []
fontdenegado = "/home/adil/PycharmProjects/pythonProject2/font/adenegado.png"
dirImagenes = "/home/adil/PycharmProjects/pythonProject2/BC/rostro"
# fichero json para Registrar Accesos al Recinto:
fileJsonAccesos = "/home/adil/PycharmProjects/pythonProject2/RegistroJsonaccesos.json"
# definir varibale global persona para almacenar datos de registro de acceso en formato json:
persona = None
id = 0


# controlador de emergencia:


class ControlAcceso:
    def __init__(self, ruta):
        # definir el indice de los puntos de entorno de los ojos:
        self.index_right_eye = [33, 160, 158, 133, 153, 144]
        self.index_left_eye = [362, 385, 387, 263, 373, 380]
        self.cord_ojo_derecho = []
        self.cord_ojo_izq = []
        self.testparpadeo = False
        self.control = ruta
        self.hilo_id1 = False
        self.hilo_id2 = False
        self.count = 0
        self.fy = []
        self.data = []
        self.anim = None
        self.testparpadeo = False
        self.step1 = False
        # variables para controlar el modo de emergencia:
        self.activo = BooleanVar()
        self.activo.set(False)
        self.peligro = False
        # controlar mensaje de estado de emerengia:
        self.countmessage = 0
        self.cargarImagenes = False
        # controlar la carga de datos al api service:
        self.loadingData = IntVar()
        # control de ejecutacion del hilo de comprobacion de identidad:
        self.pygame_thread1 = None
        self.pygame_thread2 = None
        self.control.title("Sitema De Control de Acceso Con Inteligencia Bimodal: Reconocimiento Facial & Códigos SKQR")
        self.control.geometry("1300x700")
        self.fondo = cv2.imread(filename=f'/home/adil/PycharmProjects/pythonProject2/BC/background/fondocam.png')
        self.background = cv2.resize(self.fondo, (500, 599))
        self.background = cv2.cvtColor(self.background, cv2.COLOR_BGR2RGB)
        self.backdim = Image.fromarray(self.background)
        self.fondoimag = ImageTk.PhotoImage(image=self.backdim)
        self.detimg = cv2.imread(filename=f'/home/adil/PycharmProjects/pythonProject2/BC/background/sesionoff.png')
        self.detimg = cv2.resize(self.detimg, (500, 599))
        self.detimg = cv2.cvtColor(self.detimg, cv2.COLOR_BGR2RGB)
        self.detimgicono = Image.fromarray(self.detimg)
        self.detimgicono = ImageTk.PhotoImage(image=self.detimgicono)
        self.back = Label(self.control, image=self.fondoimag, relief=RAISED, borderwidth=10, border=2, bg="blue")
        self.back.place(x=0, y=0)
        # lista para almancear las imagenes de la bc y sus nombres
        self.bc = []
        self.clases = []
        self.iconodenegado = None
        self.fotoPerfil = None
        # self.scarid = None
        self.acceso = None
        self.nombre = Label(self.control, text="invisible", bg=self.control["bg"])
        self.apellido = Label(self.control, text="invisible", bg=self.control["bg"])
        self.dni = Label(self.control, text="invisible", bg=self.control["bg"])
        self.denegado = Label(self.control, text="insivible", bg=self.control["bg"])
        self.acceso = Label(self.control, text="invisible", bg=self.control["bg"])
        self.desconocido = Label(self.control, text="invisible", bg=self.control["bg"])
        self.scarid = Label(self.control, text="invisible", bg=self.control["bg"])
        self.back = Label(self.control, text="invisible", bg=self.control["bg"])
        self.nombre_anterior = ""
        self.apellido_anterior = ""
        self.persona = None
        # definir variable para escanear codigos SKQR:
        self.SQKR = None
        # variables para contorlar modo de identificacion(protcolo de semaforos):
        self.modoskqr = False
        self.modofacial = True
        # variable para controlar el acceso modo codigos SKQR :
        self.accesosqkr = False
        self.countmodoskqr = 0
        self.semaforoRojo = False
        # contolar lectura repetetiva del codigo:
        self.skqrAux = ""
        self.textoetiquetaskqr = "No Autorizado"
        self.code = ""
        # modulo aritemetico:
        self.modulo = 0
        self.modulocalculado = False
        # comprobar si el codigo skqr es entero:
        self.esentero = False
        self.skqractualizado = False
        self.skqrAux2 = ""

        # ventana grafica de deteccion de parpadeo de ojos:

        self.subframe = Frame(self.control, borderwidth=5, relief=RAISED, width=30, height=30,
                              bg="royal blue")
        self.subframe.place(x=-1, y=291)

        # self.figura1, self.aux = pymatplot.subplots()
        # self.axes = self.figura1.add_subplot()
        # definir la figura de la grafica:
        self.figura1, self.axes = pymatplot.subplots()
        self.figura1.set_size_inches(2, 1.64)
        self.line, = self.axes.plot([], [], marker='o', label='MRT')
        self.init_cord_grafica(self.axes)
        # definir enlace de la figura con el interfaz tkinter:
        pymatplot.style.use('dark_background')
        # self.figura = Figure(figsize=(1.2, 2.0), dpi=80)
        self.canvas = FigureCanvasTkAgg(self.figura1, master=self.subframe)
        NavigationToolbar2Tk(self.canvas, self.subframe)
        # self.subframe.grid_columnconfigure(0, weight=1, uniform='fig')
        # self.canvas.get_tk_widget().grid(row=0, column=0, padx=(10, 30), pady=(20, 20), sticky='nsew')
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(side=TOP, fill=BOTH, expand=1)
        # self.canvas.get_tk_widget().pack(expand=True, fill=BOTH)
        self.frcontrol = Frame(self.control, relief=RAISED, borderwidth=10, border=5, bg="blue")
        self.frcontrol.place(x=-3, y=610)
        self.btnfinalizarCotrol = Button(self.frcontrol, text="Detener Control de Acceso",
                                         command=self.detenerControlAcceso, relief=RAISED,
                                         compound="left", font=("Helvetica", 14), width=20, height=3, borderwidth=5)
        self.btnfinalizarCotrol.grid(row=1, column=0)
        self.btnVerDetalle = Button(self.frcontrol, text="Ver SCARId de Persona", relief=RAISED, font=("Helvetica", 14),
                                    width=25, height=3, borderwidth=5, command=self.verScarid)
        self.btnVerDetalle.grid(row=1, column=1)
        self.btnRegistroAccesos = Button(self.frcontrol, text="Registro de Accesos", font=("Helvetica", 14), width=20,
                                         height=3, borderwidth=5, command=self.VerRegistroAcceso)
        self.btnRegistroAccesos.grid(row=1, column=2)
        self.btnGuradarRegistro = Button(self.frcontrol, text="Guardar Registro de Accesos", font=("Helvetica", 14),
                                         width=25, height=3, borderwidth=5, command=self.postDataJson)
        self.btnGuradarRegistro.grid(row=1, column=3)
        self.btnModoEmergencia = Button(self.frcontrol, text="Modo Emergencia", font=("Helvetica", 14), width=20,
                                        height=3, borderwidth=5, bg="red", command=self.activarEmergencia)
        self.btnModoEmergencia.grid(row=1, column=4)
        self.lbvideo = Label(self.control, relief=RAISED, borderwidth=2, border=10, bg="blue", font=("serif", 14))
        self.lbvideo.place(x=500, y=0)
        self.capture = cv2.VideoCapture(0)
        self.capture.set(3, 1200)
        self.capture.set(4, 700)
        self.webcamcontrol()
        # Interceptar el evento de cierre de la ventana
        self.control.protocol("WM_DELETE_WINDOW", self.onClosingWindow)

    def datatime(self):
        fecha = datetime.datetime.now()
        return fecha

    def localization(self):
        localizationstr = [localization['city'], localization['postal']]
        return localizationstr

    def webcamcontrol(self):
        if self.capture is not None:
            self.peligro = self.activo.get()
            # iniciar captura de camara de control de acceso:
            success, frame = self.capture.read()
            # crear una copia del frame:
            frameCopy = frame.copy()
            # Redimensionar la copia del frame:
            frameCopyResize = cv2.resize(frameCopy, (0, 0), None, 0.25, 0.25)
            # Poner en color la captur de copia frame:
            frameCopyResizeRGB = cv2.cvtColor(frameCopyResize, cv2.COLOR_BGR2RGB)
            # establacer color a la captura de control de acceso:
            frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            # mostrar y establecer la captura principal en color:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            objectFrame = frame.copy()
            # Comprobar la captura de codigos SKQR :
            if self.modulocalculado is not True:
                self.modulo = self.calcularModulo()
                self.modulocalculado = True

            self.SKQR, self.code = self.detect_SKQR(frame)
            aux = self.SKQR
            print("antesssssssssssssssssssssssssssssssssssssssssssssss:", self.SKQR)
            # protocolo de semaforos para contorlar la sincronizacion del modo de identifiacion:
            if self.SKQR is not None and (self.modofacial is False or self.modofacial is True):
                self.modoskqr = True
                self.modofacial = False

            if self.SKQR is not None and self.modoskqr is not None and self.modofacial is not True:
                # mostrar dialogo del agente aritificial scar:
                altoinfo, anchoinfo, rest = agenteinfo.shape
                frame[25:25 + altoinfo, 40:40 + anchoinfo] = agenteinfo
                # convertir el objeto frame en un objeto ImageDraw para imprimir acentos:
                image_pillow = Image.fromarray(frame)
                draw = ImageDraw.Draw(image_pillow)
                # Especificar la fuente TrueType (TTF) y el tamaño
                font_size = 12
                font = ImageFont.truetype(fontpathespanol, font_size)
                font_size = 18
                font_color = (255, 255, 255)
                texto_con_acentos = ["Modo de identificación", "mediante códigos SKQR"]
                font_with_accents = ImageFont.truetype(fontpathespanol, font_size)
                posx = 75
                posy = 50
                for t in texto_con_acentos:
                    frame = self.imprimirTextoAcentos(frame, t, (posx, posy), font_with_accents, font_color)
                    posx = posx + 20
                    posy = posy + 25

                print(self.SKQR)
                # obtener el valor de la clave ID a partir del codigo SKQR:
                if self.SKQR.isdigit():
                    self.SKQR = int(self.SKQR)
                    self.SKQR = self.SKQR % self.modulo
                    idPersona = str(self.SKQR)
                else:
                    idPersona = str(self.SKQR)

                datajson = self.ReadDataJson(jsonfile)
                for p in datajson:
                    if p['id'] == idPersona:
                        id = p
                        self.mostrarPerfil(id)
                        self.accesoskqr = True
                        self.semaforoRojo = True
                        self.textoetiquetaskqr = "Acceso Autorizado"
                        color = (0, 255, 0)
                        colorTextoblanco = (255, 255, 255)
                        self.lienzoCodigo(frame, self.code, color, self.textoetiquetaskqr, color)
                        # algoritmo modular de seguridad del codigo SKQR:
                        # self.SecurityKey(self.SKQR)

                if self.SKQR is not None and self.semaforoRojo is not True:
                    if self.skqrAux == "":
                        self.skqrAux = self.SKQR
                        print("ACCESO NO AUTORIZADO")
                        self.AccesoNoAutorizadoSKQR()
                        self.semaforoRojo = False
                        self.modofacial = True
                        color = (255, 0, 0)
                        self.textoetiquetaskqr = "Acceso No Autorizado"
                        self.lienzoCodigo(frame, self.code, color, self.textoetiquetaskqr, color)

                    if self.skqrAux != self.SKQR:
                        print("ACCESO NO AUTORIZADO")
                        self.AccesoNoAutorizadoSKQR()
                        self.skqrAux = ""
                        self.semaforoRojo = False
                        self.modofacial = True
                        color = (255, 0, 0)
                        self.textoetiquetaskqr = "Acceso No Autorizado"
                        self.lienzoCodigo(frame, self.code, color, self.textoetiquetaskqr, color)
                    if self.skqrAux == self.SKQR:
                        color = (255, 0, 0)
                        self.textoetiquetaskqr = "Acceso No Autorizado"
                        self.lienzoCodigo(frame, self.code, color, self.textoetiquetaskqr, color)
                        self.modofacial = True

                if self.SKQR is not None and self.semaforoRojo is True and self.modofacial is not True:
                    securityKey = SecurityKey(30, int(self.SKQR))
                    SKQR = securityKey.generadorsk()
                    if self.skqrAux2 == "":
                        self.skqrAux2 = self.SKQR

                        self.updateskqr(idPersona, SKQR)
                        # update el codigo skqr en la API REST:
                    if self.skqrAux2 != self.SKQR:
                        self.updateskqr(idPersona, SKQR)

                        #securityKey.VerificarCodigo()

                    self.semaforoRojo = False
                    self.modofacial = True

            # Comprobar si la captura facial es exitosa:
            if success is True and self.modofacial is not False:

                # Marcar reconocimiento Facial con la Mascara Facial:
                facedetection = FaceMascara.process(frameRGB)
                # list de resultados de las cordenadas de la mascara facial:
                cx = []
                cy = []
                cordenadas = []
                # Fecha y Hora actual de acceso:
                fecha = str(self.datatime())
                posxt = 18
                posyt = 465
                cv2.putText(frame, fecha, (posxt, posyt), cv2.FONT_HERSHEY_COMPLEX,
                            0.8, (255, 255, 255), 1)
                # impirmir localizacion de control de acceso en la pantalla:
                localstr = self.localization()

                loc = localstr[0] + ', ' + localstr[1]
                posxl = 425
                posyl = 465
                cv2.putText(frame, loc, (posxl, posyl), cv2.FONT_HERSHEY_COMPLEX, 0.8,
                            (255, 255, 255), 1)

                # comprobar si se detecta algun rostro en la captura de Camara:
                if facedetection.multi_face_landmarks and self.modofacial is not False:
                    # Recorrer los posible rostros faciales detectados en la captura:
                    for faces in facedetection.multi_face_landmarks:
                        # control de parpadeos:
                        # left_eye = faces.landmark
                        # Dibujar la mascara facial
                        mpDraw.draw_landmarks(frame, faces, FaceMascObject.FACE_CONNECTIONS, ConfigDraw, ConfigDraw)
                        # extraer la informacion de los puntos de la mascara facial(puntos del grafo facial):
                        for id, points in enumerate(faces.landmark):
                            # extraer informacion de las cordenadas de los puntos del grafo de la malla facial:
                            altura, anchura, indifirente = frame.shape
                            # print("altura:", altura, "anchura:", anchura)
                            # obtener las cordenas x, y :
                            x, y = int(points.x * anchura), int(points.y * altura)
                            # print(x, y)
                            # agregar las carodenas a la lista fx,fx y lista general de ambas cordenas:
                            cx.append(x)
                            cy.append(y)
                            cordenadas.append([id, x, y])
                            # comprobar que la lista ha capturado todas las cordenadas de la malla facial:
                            if len(cordenadas) == 468:
                                # verificar si es una persona viva:
                                # comprobar parpadeo de ojos
                                # definir las cordenadas de dos puntos del Ojo izquierdo
                                xi1, yi1 = cordenadas[362][1:]
                                self.cord_ojo_izq.append([xi1, yi1])
                                xi2, yi2 = cordenadas[385][1:]
                                self.cord_ojo_izq.append([xi2, yi2])
                                xi3, yi3 = cordenadas[386][1:]
                                self.cord_ojo_izq.append([xi3, yi3])
                                xi4, yi4 = cordenadas[387][1:]
                                self.cord_ojo_izq.append([xi4, yi4])
                                xi5, yi5 = cordenadas[263][1:]
                                self.cord_ojo_izq.append([xi5, yi5])
                                xi6, yi6 = cordenadas[373][1:]
                                self.cord_ojo_izq.append([xi6, yi6])
                                xi7, yi7 = cordenadas[374][1:]
                                self.cord_ojo_izq.append([xi7, yi7])
                                xi8, yi8 = cordenadas[380][1:]
                                self.cord_ojo_izq.append([xi8, yi8])
                                longitudIzquierdo = math.hypot(xi7 - xi3, yi7 - yi3)
                                print("longitud derecho:::::::::::::::::::::", longitudIzquierdo)
                                # definir las cordenas de los puntos de referencia del ojo derecho:
                                xd1, yd1 = cordenadas[33][1:]
                                self.cord_ojo_derecho.append([xd1, yd1])
                                xd2, yd2 = cordenadas[160][1:]
                                self.cord_ojo_derecho.append([xd2, yd2])
                                xd3, yd3 = cordenadas[145][1:]
                                self.cord_ojo_derecho.append([xd3, yd3])
                                xd4, yd4 = cordenadas[158][1:]
                                self.cord_ojo_derecho.append([xd4, yd4])
                                xd5, yd5 = cordenadas[133][1:]
                                self.cord_ojo_derecho.append([xd5, yd5])
                                xd6, yd6 = cordenadas[153][1:]
                                self.cord_ojo_derecho.append([xd6, yd6])
                                xd7, yd7 = cordenadas[159][1:]
                                self.cord_ojo_derecho.append([xd7, yd7])
                                xd8, yd8 = cordenadas[144][1:]
                                self.cord_ojo_derecho.append([xd8, yd8])
                                longitudDerecho = math.hypot(xd7 - xd3, yd7 - yd3)
                                print("longitud derecho::::::::::::::::::::::::::::", longitudDerecho)

                                # dibujar los dos puntos de referencia para determinar longitud de cierre  del
                                # ojo
                                # derecho:
                                cv2.circle(frame, (xd1, yd1), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xd2, yd2), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xd3, yd3), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xd4, yd4), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xd5, yd5), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xd6, yd6), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xd7, yd7), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xd8, yd8), 2, (255, 0, 0), cv2.FILLED)

                                # dibujar los dos puntos de referencia para determinar longitud de cierre  del
                                # ojo Izquierdo:
                                cv2.circle(frame, (xi1, yi1), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xi2, yi2), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xi3, yi3), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xi4, yi4), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xi5, yi5), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xi6, yi6), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xi7, yi7), 2, (255, 0, 0), cv2.FILLED)
                                cv2.circle(frame, (xi8, yi8), 2, (255, 0, 0), cv2.FILLED)
                                # agente arficiial:
                                altoinfo, anchoinfo, rest = agenteinfo.shape
                                frame[25:25 + altoinfo, 40:40 + anchoinfo] = agenteinfo

                                # capturar y detectar rostro facial en frameRGB:
                                faces2 = DetectFace.process(frameRGB)
                                if faces2.detections is not None:
                                    for face in faces2.detections:
                                        # encuadrar la captura facial:
                                        score = face.score
                                        score = score[0]
                                        pantallaBox = face.location_data.relative_bounding_box
                                        # umbral de captura:
                                        if score > confLimiteUmbral:
                                            print("soy el mejor ingeniero del mundo")
                                            # capturar y convertir los datos entrados por el score a pixeles:
                                            # capturar dimensionaes:
                                            xbox, ybox, anchurabox, alturabox = (pantallaBox.xmin, pantallaBox.ymin,
                                                                                 pantallaBox.width, pantallaBox.height)
                                            # convertir dimensiones en pixeles:
                                            xbox, ybox, anchurabox, alturabox = (int(xbox * anchura), int(ybox * altura)
                                                                                 , int(anchurabox * anchura),
                                                                                 int(alturabox * altura))
                                            # ajuste de anchura:
                                            ajusteanchura = (ajustex / 100) * anchurabox
                                            xbox = int(xbox - int(ajusteanchura / 2))
                                            anchurabox = int(anchurabox + ajusteanchura)

                                            # ajuste de altura:
                                            ajustealtura = (ajustey / 100) * alturabox
                                            ybox = int(ybox - ajustealtura)
                                            alturabox = int(alturabox + ajustealtura)
                                            # trato de errores de salida del margen de captura facial:
                                            if xbox < 0:
                                                xbox = 0
                                            if ybox < 0:
                                                ybox = 0
                                            if anchurabox < 0:
                                                anchurabox = 0
                                            if alturabox < 0:
                                                alturabox = 0

                                            # dibujar la pantalla de captura facial:
                                            cv2.rectangle(frame, (xbox, ybox, anchurabox, alturabox + 10), (255, 0, 0),
                                                          2)

                                            # Comprobar si la persona mira enfrente:

                                            print("comrpobar si la persona esta mirnado enfrente")
                                            # sien derecho: (equivalente al punto extremo derecho encima
                                            # de la oreja)
                                            xsd, ysd = cordenadas[139][1:]
                                            # punto en la ceja derecha:
                                            xcd, ycd = cordenadas[70][1:]
                                            # sien izquierdo:(equivalente al punto extremo izquierdo encima de la
                                            # oreja)
                                            xsi, ysi = cordenadas[368][1:]
                                            # punto en la ceja izquierda:
                                            xci, yci = cordenadas[300][1:]
                                            cv2.circle(frame, (xsd, ysd), 2, (255, 0, 0), 2)
                                            cv2.circle(frame, (xcd, ycd), 2, (255, 0, 0), 2)
                                            cv2.circle(frame, (xsi, ysi), 2, (255, 0, 0), 2)
                                            cv2.circle(frame, (xci, yci), 2, (255, 0, 0), 2)

                                            # comprobar direccion de mirada de la persona:
                                            print("-----------------------")
                                            # print(xsd, ysd)
                                            # nprint(xsi, ysi)
                                            # Comrpobar estado de emergencia inicial:
                                            self.btnModoEmergencia.config(command=lambda: self.activo.set(
                                                True) if self.peligro is False else self.activo.set(False))
                                            self.peligro = self.activo.get()
                                            print("****************************************", self.peligro)
                                            btntexto = self.btnModoEmergencia.cget('text')
                                            print(btntexto, "++++++++++++++++++++++++++++++++++++++++")
                                            if self.peligro is True:
                                                self.btnModoEmergencia.config(text="Desactivar Emergencia", bg="green")
                                                texto = ["El SCAR se encuentra", "En Modo de Emergencia"]
                                                posx1 = 50
                                                posy1 = 75
                                                for t in texto:
                                                    cv2.putText(frame, t, (posx1, posy1), cv2.FONT_HERSHEY_COMPLEX,
                                                                0.5, (255, 0, 0), 1)
                                                    posx1 = 80
                                                    posy1 = 105

                                                self.acceso.config(text="Modo Emegencia",
                                                                   font=('Helvetica', 25), bg='red',
                                                                   relief=RAISED,
                                                                   borderwidth=5, border=5)
                                                self.acceso.place(x=100, y=10)
                                                self.nombre.place_forget()
                                                self.apellido.place_forget()
                                                self.dni.place_forget()
                                                self.scarid.place_forget()
                                                self.back.place_forget()
                                                self.denegado.place_forget()
                                                self.desconocido.place_forget()

                                                self.count = 0

                                                if self.countmessage == 0:
                                                    mensaje = "El Sistema de control de acceso ha sido desactivado"
                                                    messagebox.showinfo("Estado de Emeregencia", mensaje)
                                                    self.countmessage = self.countmessage + 1

                                            btntextoemergencia = self.btnModoEmergencia.cget("text")
                                            if self.peligro is False:
                                                self.btnModoEmergencia.config(text="Modo Emeregencia", bg="red")
                                                if self.countmessage == 1:
                                                    self.acceso.place_forget()
                                                    self.nombre.place_forget()
                                                    self.apellido.place_forget()
                                                    self.dni.place_forget()
                                                    self.scarid.place_forget()
                                                    self.back.place_forget()
                                                    self.denegado.place_forget()
                                                    self.desconocido.place_forget()
                                                    self.countmessage = 0

                                            # condicion de deteccion de posicion forntal del rostro:
                                            if (xcd > xsd and xci < xsi and self.step1 is not True and
                                                    self.peligro is False):
                                                controlFase = 1
                                                bandera = 0
                                                print("estas mirando enfrente")
                                                if self.hilo_id1 is False and self.hilo_id2 is False:
                                                    self.pygame_thread1 = self.definirHIlo(self.agentVoice, testvivo)
                                                    self.startThread(self.pygame_thread1)
                                                    self.hilo_id1 = True
                                                texto = ["Bienvenido/a A", "Nuestro Evento"]
                                                posx1 = 50
                                                posy1 = 75
                                                for t in texto:
                                                    cv2.putText(frame, t, (posx1, posy1), cv2.FONT_HERSHEY_COMPLEX,
                                                                0.8, (255, 255, 255), 1)
                                                    posx1 = 80
                                                    posy1 = 105

                                                dim_left_eye = self.DimensionesOjo(self.cord_ojo_izq)
                                                dim_right_eye = self.DimensionesOjo(self.cord_ojo_derecho)
                                                print("dim left eye:", dim_left_eye)
                                                print("dim right eye:", dim_right_eye)
                                                dim_media_ojos = ((dim_left_eye + dim_right_eye) / 2)
                                                distancia = self.distanciaDeCamra(xsi, xsd)
                                                eyePointsMove.append(dim_media_ojos)
                                                print(eyePointsMove)

                                                self.fy.append(longitudDerecho)
                                                self.subframe.bind("<Enter>", lambda event: self.runGraph())
                                                # self.subframe.bind("<Leave>", lambda event: self.stopDataGraph())

                                                # self.anim = animation.FuncAnimation(self.figura1, self.updateGrafica,
                                                # interval=5000)
                                                # self.bar(self.axes, longitudDerecho, self.datatime())

                                                # plot1 = self.graficaMove.add_subplot(111)

                                                # plot1.plot(self.fy)
                                                # Reconocimiento facial(procesando imagenes):
                                                umbral = 9
                                                # controlar cierre de ojos
                                                if (longitudIzquierdo <= umbral and longitudDerecho <= umbral and
                                                        distancia > 130
                                                        and self.testparpadeo is False):
                                                    self.count = self.count + 1
                                                    self.testparpadeo = True
                                                elif longitudDerecho > 9 and longitudIzquierdo > 9:
                                                    # controlar apertura de ojos y establecer valor de parpadeo a false
                                                    self.testparpadeo = False

                                                elif distancia < 130:
                                                    # Controlar distncia del personal de la captura de control de acceso
                                                    audio = ("/home/adil/PycharmProjects/pythonProject2/alertvoice"
                                                             "/acercate.mp3")
                                                    pygame_thread2 = threading.Thread(target=self.agentVoice,
                                                                                      args=(audio,),
                                                                                      daemon=True)
                                                    pygame_thread2.start()
                                                elif self.count > 2 and self.peligro is False:
                                                    # Comprobar identidad de la persona:
                                                    self.step1 = True
                                                else:
                                                    print("ojo abierto")
                                                    print("distancia:::", distancia)

                                                cv2.putText(frame, f'Contar Parapdeo:{self.count}', (175, 135),
                                                            cv2.FONT_HERSHEY_COMPLEX, 0.5, (255, 255, 255), 1)
                                                cv2.putText(frame, f'Distancia:{distancia}',
                                                            (500, 40),
                                                            cv2.FONT_HERSHEY_COMPLEX, 0.5, (255, 255, 255), 1)
                                                # ++++++++ aqui audio de bievenida inicio:


                                            elif (xcd < xsd or xci > xsi) and self.peligro is False:

                                                texto = ["Porfavor, mire enfrente", "la camara"]
                                                posx1 = 60
                                                posy1 = 80
                                                textoaudio = ''
                                                for t in texto:
                                                    cv2.putText(frame, t, (posx1, posy1), cv2.FONT_HERSHEY_COMPLEX,
                                                                0.6, (255, 0, 0), 1)
                                                    textoaudio += t
                                                    posy1 = 100
                                                    posx1 = 90

                                                # crear un objecto de audio tipo gtts:
                                                # prueba = "porfavor, mira enfrente la camara.gracias"
                                                # objectVoice = gTTS(text=prueba, lang='es')
                                                # guardar el audio:
                                                audio = "/home/adil/PycharmProjects/pythonProject2/alertvoice/mirarEnfrente.mp3"
                                                # objectVoice.save(audio)
                                                # reproducir el audio:
                                                if self.hilo_id2 is False and self.hilo_id1 is True and self.peligro is False:
                                                    pygame_thread2 = threading.Thread(target=self.agentVoice,
                                                                                      args=(audio,),
                                                                                      daemon=True)
                                                    pygame_thread2.start()
                                                    self.hilo_id1 = False
                                                    self.hilo_id2 = True
                                                self.count = 0

                                            if self.step1 is True and longitudIzquierdo > 10 and longitudDerecho > 10 \
                                                    and self.peligro is False:
                                                print("comprobar identidad")
                                                faces = fr.face_locations(frameCopyResizeRGB)
                                                facesencoding = fr.face_encodings(frameCopyResizeRGB, faces)
                                                # iterar sobre todos los posibles rostros faciales capturados:
                                                for (top, right, bottom, left), facesLoc in zip(faces, facesencoding):
                                                    # comparar las capturas faciales con las imagenes:
                                                    # FaceCodeImg = self.code_images(self.bc)
                                                    print("********************++")
                                                    # print(self.bc)
                                                    # print(FaceCode)
                                                    comparar = fr.compare_faces(FaceCode, facesLoc)
                                                    # comprobar similitud:
                                                    # comparar = 0
                                                    # sim = fr.face_distance(FaceCode, facesCode)
                                                    print(
                                                        "hello aquiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii")
                                                    # ncontrar el índice del valor mínimo a lo largo de un eje en
                                                    # un array en caso si existe
                                                    # minimiaSimilitud = np.argmin(sim)
                                                    if True in comparar and self.peligro is False:
                                                        print("acceso permitido")
                                                        index = comparar.index(True)
                                                        print("pase por favor señor:", self.clases[index])
                                                        nombreImg, extension = self.clases[index]
                                                        idPersona = nombreImg
                                                        nombreImg = nombreImg + extension
                                                        fotoPerfil = cv2.imread(filename=f'/home/adil/PycharmProjects'
                                                                                         f'/pythonProject2/BC'
                                                                                         f'/rostro/{nombreImg}')

                                                        self.fotoPerfil = cv2.resize(fotoPerfil, (210, 200))
                                                        self.fotoPerfil = cv2.cvtColor(self.fotoPerfil,
                                                                                       cv2.COLOR_BGR2RGB)
                                                        self.fotoPerfil2 = Image.fromarray(self.fotoPerfil)
                                                        self.fotoPerfil2 = ImageTk.PhotoImage(image=self.fotoPerfil2)
                                                        self.back.config(image=self.fotoPerfil2,
                                                                         relief=RAISED, borderwidth=10, border=9,
                                                                         bg="blue")
                                                        self.back.place(x=15, y=70)
                                                        self.acceso.config(text="Acceso Permitido",
                                                                           font=('Helvetica', 25), bg='green',
                                                                           relief=RAISED,
                                                                           borderwidth=5, border=5)
                                                        self.acceso.place(x=100, y=10)
                                                        datajson = self.ReadDataJson(jsonfile)
                                                        print(datajson)
                                                        for p in datajson:
                                                            if p['id'] == idPersona:
                                                                self.persona = p
                                                                id = p['id']
                                                                nombre = p['nombre']
                                                                apellido = p['apellido']
                                                                dni = p['dni_nie_pasaporte']
                                                                print(id, nombre, apellido)
                                                                self.scarid.config(text="SCAR ID",
                                                                                   font=('Helvetica', 25), bg='green',
                                                                                   relief=RAISED,
                                                                                   borderwidth=5, border=5)
                                                                self.scarid.place(x=300, y=100)
                                                                # self.scarid.config(text='SCAR ID:')
                                                                self.denegado.place_forget()
                                                                self.nombre.config(text=f'{nombre}', padx=10, pady=5,
                                                                                   font=('Helvetica', 25),
                                                                                   relief=RAISED, bg=self.control['bg'],
                                                                                   borderwidth=10, border=4)
                                                                self.nombre.place(x=280, y=180)
                                                                self.apellido.config(text=f'{apellido}',
                                                                                     relief=RAISED,
                                                                                     borderwidth=10, border=4, padx=10,
                                                                                     pady=5, font=('Helvetica', 25))
                                                                self.apellido.place(x=280, y=240)
                                                                self.dni.config(text=f'{dni}',
                                                                                font=('Helvetica', 25),
                                                                                borderwidth=10, border=4,
                                                                                relief=RAISED, padx=10, pady=5)
                                                                self.dni.place(x=280, y=300)
                                                                self.desconocido.place_forget()
                                                                nombre_actual = nombre
                                                                apellido_actual = apellido

                                                        if self.nombre_anterior == "":
                                                            self.nombre_anterior = nombre_actual
                                                            self.apellido_anterior = apellido_actual
                                                            # Generar voz de bienvenida al evento:
                                                            # crear un objecto de audio tipo gtts:
                                                            prueba = f"Bienvenido al Evento,{self.nombre_anterior} {self.apellido_anterior}pase por favor"
                                                            objectVoice = gTTS(text=prueba, lang='es')
                                                            objectVoice.save("alertvoice/bienvenida.mp3")
                                                            # guardar el audio:
                                                            audio = ("/home/adil/PycharmProjects/pythonProject2"
                                                                     "/alertvoice/bienvenida.mp3")
                                                            pygame_thread3 = threading.Thread(
                                                                target=self.agentVoice,
                                                                args=(audio,),
                                                                daemon=True)
                                                            pygame_thread3.start()
                                                            # Registrar Acceso de persona al Recinto:
                                                            horaDeAcceso = datetime.datetime.now()
                                                            self.persona["FechaHoraAcceso"] = horaDeAcceso.strftime(
                                                                '%D:%B'
                                                                ':%Y:%H:%M:%S')
                                                            self.persona['acceso'] = p['acceso'] = 'yes'
                                                            self.RegistrarAcceso(self.persona)
                                                        elif self.nombre_anterior != nombre_actual:
                                                            self.nombre_anterior = nombre_actual
                                                            # Generar voz de bienvenida al evento:
                                                            # crear un objecto de audio tipo gtts:
                                                            prueba = f"Bienvenido al Evento,{self.nombre_anterior} pase por favor"
                                                            objectVoice = gTTS(text=prueba, lang='es')
                                                            objectVoice.save("alertvoice/bienvenida.mp3")
                                                            # guardar el audio:
                                                            audio = ("/home/adil/PycharmProjects/pythonProject2"
                                                                     "/alertvoice/bienvenida.mp3")

                                                            pygame_thread3 = threading.Thread(
                                                                target=self.agentVoice,
                                                                args=(audio,),
                                                                daemon=True)
                                                            pygame_thread3.start()
                                                            # Registrar Acceso de persona al Recinto:
                                                            horaDeAcceso = datetime.datetime.now()
                                                            self.persona["FechaHoraAcceso"] = horaDeAcceso.strftime(
                                                                '%D:%B'
                                                                ':%Y:%H:%M:%S')
                                                            self.persona['acceso'] = p['acceso'] = 'yes'
                                                            self.RegistrarAcceso(self.persona)
                                                        self.step1 = False
                                                        self.count = 0
                                                    elif self.peligro is False:
                                                        # Alert()
                                                        print("Acceso denegado")
                                                        # self.nombre.config(text="", bg=self.control["bg"], bd=0,
                                                        #                 font=("Arial", 0))

                                                        self.nombre.place_forget()
                                                        self.apellido.place_forget()
                                                        self.dni.place_forget()
                                                        self.acceso.place_forget()
                                                        self.denegado.config(text="Acceso Denegado",
                                                                             font=('Helvetica', 25), bg='red',
                                                                             relief=RAISED,
                                                                             borderwidth=5, border=5)
                                                        self.denegado.place(x=100, y=10)
                                                        self.desconocido.config(text="Rostro Facial Desconocido",
                                                                                font=("Helvetica", 13), bg='red',
                                                                                relief=RAISED,
                                                                                borderwidth=5, border=5)
                                                        self.desconocido.place(x=270, y=240)
                                                        self.icono = cv2.imread("/home/adil/PycharmProjects"
                                                                                "/pythonProject2/font/adenegado.png")
                                                        self.icono = cv2.resize(self.icono, (210, 200))
                                                        self.iconocolor = cv2.cvtColor(self.icono, cv2.COLOR_BGR2RGB)
                                                        self.iconocolorarray = Image.fromarray(self.iconocolor)
                                                        self.iconocolorarraytk = ImageTk.PhotoImage(
                                                            image=self.iconocolorarray)
                                                        self.back.config(image=self.iconocolorarraytk,
                                                                         relief=RAISED, borderwidth=10, border=9,
                                                                         bg="blue")
                                                        self.back.place(x=15, y=70)

                                                        for i in range(3):
                                                            self.Beep()

                                                        self.step1 = False
                                                        self.count = 0
                                                        continue

                                                    # self.cargarBcRostros()

                                                # self.cargarImagenes = True

                # redimensionar la camara:
                frame = imutils.resize(frame, width=778)
                # convetir captura de camara en fragmentos de imagenes para la transmision de video en tkinter:
                img = Image.fromarray(frame)
                imagen = ImageTk.PhotoImage(image=img)
                self.lbvideo.config(image=imagen)
                self.lbvideo.image = imagen
                self.lbvideo.after(40, self.webcamcontrol)
        else:
            self.capture.release()

    def updateskqr(self, id, skqr):
        print("update codigo skqr")
        postApiRest = False
        datos = {
            "persona": [
                {
                    "id": id,
                    "skqr": skqr
                }
            ]
        }

        while postApiRest is False:
            try:
                response = requests.post(urlskqr, json=datos)
                self.LaodingDataWindowSKQR()
                for i in range(3):
                    time.sleep(0.09)
                    self.loadingData.set(i + 1)
                    root.update_idletasks()
                loadwindow.destroy()
                postApiRest = True
                return response.text
            except requests.RequestException as e:
                transferencia = False
                return f"Error al enviar la solicitud: {str(e)}"

    def LaodingDataWindowSKQR(self):
        global loadwindow
        # definir ventana para reflejar el progreso de la carga de datos:
        loadwindow = Toplevel()
        loadwindow.title("Actualizar Datos Al API REST...")
        loadwindow.geometry("600x100")
        mensaje = Label(loadwindow,
                        text="Tratamiento de seguridad, por favor, espere un momento…")
        mensaje.pack()
        progress = ttk.Progressbar(loadwindow, length=500, mode="determinate", variable=self.loadingData)
        progress.pack(pady=10)

    def imprimirTextoAcentos(self, imagen, texto, posicion, fuente, color=(0, 0, 255)):
        pil_image = Image.fromarray(imagen)
        draw = ImageDraw.Draw(pil_image)
        draw.text(posicion, texto, font=fuente, fill=color)
        return np.array(pil_image)

    def LaodingDataWindow(self):
        global loadwindow
        # definir ventana para reflejar el progreso de la carga de datos:
        loadwindow = Toplevel()
        loadwindow.title("Cargando Datos Al API REST...")
        loadwindow.geometry("600x100")
        mensaje = Label(loadwindow,
                        text="El SCAR está transfiriendo los datos al servidor local, por favor, espere un momento…")
        mensaje.pack()
        progress = ttk.Progressbar(loadwindow, length=500, mode="determinate", variable=self.loadingData)
        progress.pack(pady=10)

    def detect_SKQR(self, frame):
        # obtener el array de datos del codigo SKQR capturado:
        codigos = pycode.decode(frame)
        for code in codigos:
            try:
                datos_bytes = code.data.decode("utf-8")
                return datos_bytes, code
            except UnicodeDecodeError:
                pass

        return None, None

    def lienzoCodigo(self, frame, code, color, texto, colorTexto):
        # obtener las cordenadas del cuadro delimitador del codigo capturado:
        (x, y, z, t) = code.rect
        # dibujar el cuadro identificador del codigo capturado:

        cv2.rectangle(frame, (x, y), (x + z, y + t), color, 2)
        cord_x = x + z
        cord_y = y + t
        # Etiqueta texto sobre el lienzo del codigo:
        posicionTexto = (cord_x, cord_y - 10)  # Ajusta la posición del texto según tus necesidades
        font = cv2.FONT_HERSHEY_SIMPLEX
        tamaniofuente = 1
        grosorTexto = 1
        cv2.putText(frame, texto, posicionTexto, font, tamaniofuente, colorTexto, grosorTexto)

    def postDataJson(self):
        self.step1 = False
        transferencia = False
        global loadwindow
        url = "https://adilappiam.000webhostapp.com/scar/rest/postAcceso.php"
        urljson = "/home/adil/PycharmProjects/pythonProject2/RegistroJsonaccesos.json"
        datos = self.ReadDataJson(urljson)
        # controlar la conexion con el servidor API REST:
        while transferencia is False:
            try:
                response = requests.post(url, json=datos)
                self.LaodingDataWindow()
                for i in range(100):
                    time.sleep(0.09)
                    self.loadingData.set(i + 1)
                    root.update_idletasks()
                loadwindow.destroy()
                transferencia = True
                return response.text
            except requests.RequestException as e:
                transferencia = False
                return f"Error al enviar la solicitud: {str(e)}"

    def activarEmergencia(self):
        print("presionadoooooooooooooooooooooooooo", self.activo)
        # AlertaEmergencia = CustomDialog(root, "¿Desea usted continuar con la activación del modo de emergencia?")
        # root.wait_window(AlertaEmergencia)

    def VerRegistroAcceso(self):
        persona = leerdatos()
        RegistroAcceso(persona)

    def verScarid(self):
        # pid = int(persona['id'])
        print(self.persona)
        s = ScarId(self.persona)

    def ReadDataJson(self, datajsonfile):
        # definir varibale datajson donde se va almacenar todos los datos del fichero:
        datajson = None
        try:
            with open(datajsonfile, "r") as pf:
                datajson = json.load(pf)
        except FileNotFoundError:
            print("Fichero No Encontrado")
        except json.JSONDecodeError:
            print("Problema de Decodicificaicon del fichero Json")

        return datajson

    def RegistrarAcceso(self, aux):
        datos = {"persona": []}
        try:
            with open(fileJsonAccesos, 'r') as pf:
                datos = json.load(pf)
                os.remove(fileJsonAccesos)
                with open(fileJsonAccesos, 'w') as pfn:
                    datos["persona"].append(aux)
                    print(datos)
                    json.dump(datos, pfn, indent=2)
        except json.JSONDecodeError:
            try:
                with open(fileJsonAccesos, 'w') as pfnew:
                    datos["persona"].append(aux)
                    json.dump(datos, pfnew, indent=2)
            except Exception as e:
                print("Error json file:", e)
        except FileNotFoundError:
            try:
                with open(fileJsonAccesos, 'w') as pfnew:
                    datos["persona"].append(aux)
                    json.dump(datos, pfnew, indent=2)
            except Exception as e:
                print("Error json file:", e)

    def Beep(self):
        pygame.mixer.init()
        alert = pygame.mixer.Sound("/home/adil/PycharmProjects/pythonProject2/alert sound/beep-beep-6151.mp3")
        alert.play()
        pygame.time.delay(1000)

    def cargarBcRostros(self):
        for bcimg in bcImagenes:
            # cargar los imagenes desde la base de conocimineto de rostros:
            img = cv2.imread(f"/home/adil/PycharmProjects/pythonProject2/BC/rostro/{bcimg}")
            # img = fr.load_image_file(f"/home/adil/PycharmProjects/pythonProject2/BC/rostro/{bcimg}")
            # almacenar la imagen en la BC:
            self.bc.append(img)
            # guardar el nombre de las imagenes:
            self.clases.append(os.path.splitext(bcimg))

        return self.bc

    def code_images(self, images):
        listaImagenes = []
        # Recorrer la lista de imagenes:
        for img in images:
            # correccion de colores:
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            # codificar las imagenes:
            imgCode = fr.face_encodings(img)[0]
            # comprobar que la imagen es de una persona:
            if not any(imgCode):
                continue
            else:
                listaImagenes.append(imgCode)

        return listaImagenes

    def runGraph(self):
        self.anim = animation.FuncAnimation(self.figura1, self.updateGrafica, interval=5000)

    def starDataGraph(self, event):
        self.anim_thread = threading.Thread(target=self.runGraph)
        self.anim_thread.start()

    def stopDataGraph(self, event):
        self.anim_thread = threading.Thread(target=self.runGraph)
        self.anim.stop()

    def init_cord_grafica(self, axes):
        axes.set_title("Detector de vida")
        axes.set_ylabel("Parpadeos")
        axes.set_xlabel("Tiempo")
        # axes.set_xlim(0, 100)
        # axes.set_ylim(0, 15)
        axes.legend()

    def generate_data(self):
        return np.random.rand()

    def updateGrafica(self, frame):
        # Generar nuevos datos en tiempo real
        x_data = np.append(self.line.get_xdata(), frame)
        y_data = np.append(self.line.get_ydata(), self.generate_data())

        # Limitar la cantidad de datos mostrados (ajustar según sea necesario)
        max_move_points = 10
        if len(x_data) > max_move_points:
            x_data = x_data[-max_move_points:]
            y_data = y_data[-max_move_points:]

        self.line.set_xdata(x_data)
        self.line.set_ydata(y_data)

        # Ajustar los límites de los ejes según los nuevos datos
        self.axes.set_xlim(min(x_data), max(x_data))
        self.axes.set_ylim(min(y_data) - 0.1, max(y_data) + 0.1)

        # Redibujar la gráfica
        self.figura1.canvas.draw()

    def bar(self, axes, eyemove, tiempo):
        axes.bar(eyemove, tiempo)

    def data_gen(self):
        for k in range(100):
            t = k / 100
            yield 0.5 * np.sin(40 * t) * np.exp(-2 * t)

    def init_animation(self, valor):
        def animate(valor):
            valor_aux = valor
            self.data.append(valor_aux)
            linea.set_data(range(0, 100), self.data)
            return linea

        if self.anim is None:
            linea = self.graph.plot([], [], color='#80FF00')[0]
            data = collections.deque([0] * 100, maxlen=100)
            self.anim = animation.FuncAnimation(self.figura1, animate,
                                                self.data_gen, interval=5)
            self.figura1.draw()
            self.anim.event_source.start()

    def DimensionesOjo(self, cord):
        v1 = np.linalg.norm(np.array(cord[1]) - np.array(cord[7]))
        v2 = np.linalg.norm(np.array(cord[2]) - np.array(cord[6]))
        v3 = np.linalg.norm(np.array(cord[3]) - np.array(cord[5]))
        v4 = np.linalg.norm(np.array(cord[0]) - np.array(cord[4]))
        dimOjo = (v1 + v2 + v3) / (2 * v4)
        return dimOjo

    def distanciaDeCamra(self, sd, si):
        distancia = np.linalg.norm((si - sd))
        return distancia

    def graphMoveEyes(self, eyepointsMove, moveLine):
        global figura
        vPoints = np.linspace(0, 1, 50)
        if moveLine == []:

            pymatplot.style.use("ggplot")
            pymatplot.ion()
            figura = Figure(figsize=(2.2, 2.0), dpi=100)
            figura, aux = pymatplot.subplots()
            moveLine = aux.plot(vPoints, eyePointsMove)
            pymatplot.ylim(0.1, 0.4)
            pymatplot.xlim(0, 1)
            pymatplot.ylabel("Parpadoes", fontsize=18)
            pymatplot.xlabel("Tiempo")

        else:
            moveLine.set_ydata(eyepointsMove)
            figura.canvas.draw()
            figura.canvas.flush.events()

        return moveLine

    def definirHIlo(self, funcion, voice):
        hilo = threading.Thread(target=funcion, args=(voice,), daemon=True)
        return hilo

    def startThread(self, hilo):
        hilo.start()

    def waitThread1(self):
        self.pygame_thread2.join()

    def agentVoice(self, audio):
        # os.system("mpg123 " + audio)
        pygame.mixer.init()
        pygame.mixer_music.load(audio)
        pygame.mixer_music.play()
        # pygame.time.wait(int(noti.get_length()*1000))
        pygame.time.delay(5000)
        # pygame.quit()

    def onClosingWindow(self):
        self.capture.release()
        self.control.destroy()

    def detenerControlAcceso(self):
        self.capture.release()
        self.control.destroy()

    def ReconocimientoFacial(self):
        print("reconocimiento facial")

    def mostrarPerfil(self, p):
        self.persona = p
        idimagen = p['id']
        posibles_extensiones = [".jpg", ".jpeg", ".png", ".gif", ".bmp"]
        for extension in posibles_extensiones:
            nombreImagen = os.path.join(dirImagenes, idimagen + extension)
            print(nombreImagen)
            if os.path.exists(nombreImagen):
                nombreImg = nombreImagen
                print("aqui nombre imagen:", nombreImg)
        fotoPerfil = cv2.imread(filename=f'{nombreImg}')

        self.fotoPerfil = cv2.resize(fotoPerfil, (210, 200))
        self.fotoPerfil = cv2.cvtColor(self.fotoPerfil,
                                       cv2.COLOR_BGR2RGB)
        self.fotoPerfil2 = Image.fromarray(self.fotoPerfil)
        self.fotoPerfil2 = ImageTk.PhotoImage(image=self.fotoPerfil2)
        self.back.config(image=self.fotoPerfil2,
                         relief=RAISED, borderwidth=10, border=9,
                         bg="blue")
        self.back.place(x=15, y=70)
        self.acceso.config(text="Acceso Permitido",
                           font=('Helvetica', 25), bg='green',
                           relief=RAISED,
                           borderwidth=5, border=5)
        self.acceso.place(x=100, y=10)
        id = p['id']
        nombre = p['nombre']
        apellido = p['apellido']
        dni = p['dni_nie_pasaporte']
        print(id, nombre, apellido)
        self.scarid.config(text="SCAR ID",
                           font=('Helvetica', 25), bg='green',
                           relief=RAISED,
                           borderwidth=5, border=5)
        self.scarid.place(x=300, y=100)
        # self.scarid.config(text='SCAR ID:')
        self.denegado.place_forget()
        self.nombre.config(text=f'{nombre}', padx=10, pady=5,
                           font=('Helvetica', 25),
                           relief=RAISED, bg=self.control['bg'],
                           borderwidth=10, border=4)
        self.nombre.place(x=280, y=180)
        self.apellido.config(text=f'{apellido}',
                             relief=RAISED,
                             borderwidth=10, border=4, padx=10,
                             pady=5, font=('Helvetica', 25))
        self.apellido.place(x=280, y=240)
        self.dni.config(text=f'{dni}',
                        font=('Helvetica', 25),
                        borderwidth=10, border=4,
                        relief=RAISED, padx=10, pady=5)
        self.dni.place(x=280, y=300)
        self.desconocido.place_forget()
        nombre_actual = nombre
        apellido_actual = apellido
        if self.nombre_anterior == "":
            self.nombre_anterior = nombre_actual
            self.apellido_anterior = apellido_actual
            prueba = f"Bienvenido al Evento,{self.nombre_anterior} {self.apellido_anterior}pase por favor"
            objectVoice = gTTS(text=prueba, lang='es')
            objectVoice.save("alertvoice/bienvenida.mp3")
            # guardar el audio:
            audio = ("/home/adil/PycharmProjects/pythonProject2"
                     "/alertvoice/bienvenida.mp3")
            pygame_thread3 = threading.Thread(
                target=self.agentVoice,
                args=(audio,),
                daemon=True)
            pygame_thread3.start()
            # Registrar Acceso de persona al Recinto:
            horaDeAcceso = datetime.datetime.now()
            self.persona["FechaHoraAcceso"] = horaDeAcceso.strftime(
                '%D:%B'
                ':%Y:%H:%M:%S')
            self.persona['acceso'] = p['acceso'] = 'yes'
            self.RegistrarAcceso(self.persona)
        elif self.nombre_anterior != nombre_actual:
            self.nombre_anterior = nombre_actual
            # Generar voz de bienvenida al evento:
            # crear un objecto de audio tipo gtts:
            prueba = f"Bienvenido al Evento,{self.nombre_anterior} pase por favor"
            objectVoice = gTTS(text=prueba, lang='es')
            objectVoice.save("alertvoice/bienvenida.mp3")
            # guardar el audio:
            audio = ("/home/adil/PycharmProjects/pythonProject2"
                     "/alertvoice/bienvenida.mp3")

            pygame_thread3 = threading.Thread(
                target=self.agentVoice,
                args=(audio,),
                daemon=True)
            pygame_thread3.start()
            # Registrar Acceso de persona al Recinto:
            horaDeAcceso = datetime.datetime.now()
            self.persona["FechaHoraAcceso"] = horaDeAcceso.strftime(
                '%D:%B'
                ':%Y:%H:%M:%S')
            self.persona['acceso'] = p['acceso'] = 'yes'
            self.RegistrarAcceso(self.persona)

    def AccesoNoAutorizadoSKQR(self):
        self.nombre.place_forget()
        self.apellido.place_forget()
        self.dni.place_forget()
        self.acceso.place_forget()
        self.denegado.config(text="Acceso Denegado",
                             font=('Helvetica', 25), bg='red',
                             relief=RAISED,
                             borderwidth=5, border=5)
        self.denegado.place(x=100, y=10)
        self.desconocido.config(text="Código SKQR No reconocido",
                                font=("Helvetica", 12), bg='red',
                                relief=RAISED,
                                borderwidth=5, border=5)
        self.desconocido.place(x=270, y=240)
        self.icono = cv2.imread("/home/adil/PycharmProjects"
                                "/pythonProject2/font/adenegado.png")
        self.icono = cv2.resize(self.icono, (210, 200))
        self.iconocolor = cv2.cvtColor(self.icono, cv2.COLOR_BGR2RGB)
        self.iconocolorarray = Image.fromarray(self.iconocolor)
        self.iconocolorarraytk = ImageTk.PhotoImage(
            image=self.iconocolorarray)
        self.back.config(image=self.iconocolorarraytk,
                         relief=RAISED, borderwidth=10, border=9,
                         bg="blue")
        self.back.place(x=15, y=70)

        for i in range(2):
            self.Beep()

    def calcularModulo(self):
        modulo, i = 0, 0
        datajson = self.ReadDataJson(jsonfile)
        for p in datajson:
            i = i + 1

        modulo = i - 1
        return modulo


class SecurityKey(ControlAcceso):
    def __init__(self, modulo, semilla):
        self.base = modulo
        self.k = random.randint(1, 100)
        self.x_n = [0] * 2
        self.x_n[0] = semilla
        self.sk = 0

    def generadorsk(self):
        if self.x_n[1] == 0:
            self.sk = self.x_n[0] + self.k * self.base
            return self.sk
        else:
            self.sk = self.x_n[1] + self.k * self.base
            self.x_n[0] = self.x_n[1]
            self.x_n[1] = self.sk
            return self.sk

    def VerificarCodigo(self):
        if self.sk % self.base == self.x_n[0]:
            print("correcto")


if __name__ == "__main__":
    root = Tk()
    btn_aceptar_hija = StringVar()
    controlApp = ControlAcceso(root)
    bc = controlApp.cargarBcRostros()
    FaceCode = controlApp.code_images(bc)
    root.mainloop()
