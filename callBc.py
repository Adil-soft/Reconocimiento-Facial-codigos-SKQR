import time
from tkinter import *
from tkinter import PhotoImage
import os
import cv2
from PIL import Image, ImageTk
from ApiRestImage import apiServiceImg


class CallBc:
    def __init__(self, root):
        self.pathBc = "/home/adil/PycharmProjects/pythonProject2/BC/rostro"
        self.app = root
        self.app.title("Base de Conocimiento De Rostros")
        self.app.geometry("1720x700")
        self.fr = Frame(self.app, relief=RAISED, borderwidth=5)
        self.fr.place(x=900, y=40)
        self.dialog = Frame(self.app, relief=RAISED, borderwidth=10, width=800, height=400, bg="white")
        self.dialog.propagate(False)
        self.dialog.place(x=50, y=40)
        self.dialogtxt = Frame(self.app, relief=RAISED, borderwidth=10, width=800, height=200, bg="gray")
        self.dialogtxt.propagate(False)
        self.dialogtxt.place(x=50, y=450)
        self.estado = Label(self.dialog, font=10, background="white")
        self.estado.place(x=10, y=20)
        self.estado2 = Label(self.dialogtxt, font=10, background="white")
        self.estado2.place(x=10, y=10)

        self.titulo = Label(self.app, text="Ventana de Dialogo", relief=RAISED, borderwidth=2)
        self.titulo.place(x=345, y=15)
        self.estado.config(text="La Base De Conocimiento Esta Vacia")
        self.cargarbc = Button(self.fr, text="Cargar La Base DE Conocimiento", width=30, height=3, bg="green",
                               command=self.imagenesbc)
        self.actualziar = Button(self.fr, text="Actualziar La Base De Conocimiento", width=30, height=3, command=self.actualizarbc)
        self.limpiarbc = Button(self.fr, text="Borrar Base de Conocimiento", width=30, height=3, bg="red",
                                command=self.borrarBc)
        self.salirbc = Button(self.fr, text="Cerrar", width=30, height=3, command=self.salirBC)
        self.cargarbc.pack()
        self.actualziar.pack()
        self.limpiarbc.pack()
        self.salirbc.pack()

    def salirBC(self):
        self.app.destroy()

    def estadobc(self):
        listabc = []
        test = not any(os.listdir(self.pathBc))
        if test:
            labeltxt = "La Base de Conocimiento Del Servidor Esta Vacia"
            self.estado.config(text=labeltxt)
            # cargar la base de conocimiento a traves el Api Service de Imangenes desde Servidor Web
            apiServiceImg()
        else:
            rostros = os.listdir(self.pathBc)
            for t in rostros:
                listabc.append(t)
                self.estado.config(text='\n'.join(map(str, listabc)))
                self.app.update()
                time.sleep(1)

    def imagenesbc(self):
        listabc = []
        urlbc = ""
        test = not any(os.listdir(self.pathBc))
        if test:
            labeltxt = "La Base de Conocimiento Del Servidor Esta Vacia"
            self.estado.config(text=labeltxt)
        else:
            rostros = os.listdir(self.pathBc)
            for face in rostros:
                urlbc = f'/home/adil/PycharmProjects/pythonProject2/BC/rostro/{face}'
                imguser = cv2.imread(filename=f'{urlbc}')
                imguserdim = cv2.resize(imguser, (240, 240))
                imguserdim = cv2.cvtColor(imguserdim, cv2.COLOR_BGR2RGB)
                imguserdim = Image.fromarray(imguserdim)
                img = ImageTk.PhotoImage(image=imguserdim)
                self.estado.config(image=img)
                self.estado.image = img
                listabc.append(urlbc)
                self.estado2.config(text='\n(SCAR APPIAM)#'.join(map(str, listabc)))
                print(urlbc)
                self.app.update()
                time.sleep(1)

    def borrarBc(self):
        lista = os.listdir(self.pathBc)
        listabc = []
        for face in lista:
            path = os.path.join(self.pathBc, face)
            if os.path.isfile(path):
                os.remove(path)
                listabc.append(path)
                self.estado2.config(text='(SCAR APPIAM)#\n Removed:'.join(map(str, listabc)))

    def actualizarbc(self):
        listabc = []
        urlbc = ""
        test = not any(os.listdir(self.pathBc))
        if test:
            labeltxt = "La Base de Conocimiento Del Servidor Esta Vacia"
            self.estado.config(text=labeltxt)
        else:
            rostros = os.listdir(self.pathBc)
            for face in rostros:
                urlbc = f'/home/adil/PycharmProjects/pythonProject2/BC/rostro/{face}'
                imguser = cv2.imread(filename=f'{urlbc}')
                imguserdim = cv2.resize(imguser, (240, 240))
                imguserdim = cv2.cvtColor(imguserdim, cv2.COLOR_BGR2RGB)
                imguserdim = Image.fromarray(imguserdim)
                img = ImageTk.PhotoImage(image=imguserdim)
                self.estado.config(image=img)
                self.estado.image = img
                self.estado.pack(side="left")
                listabc.append(urlbc)
                self.estado2.config(text='\n(SCAR APPIAM)#'.join(map(str, listabc)))
                print(urlbc)
                self.app.update()
                time.sleep(1)
