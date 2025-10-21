import json
from tkinter import *
import requests
from PIL import *
import customtkinter as cs
import cv2
from PIL import Image, ImageTk
from alerta import Alert


# establacer conexion con el Api Service PHP
def ApiService(id):
    # definir la ulr del api service:
    urlBase = "https://adilappiam.000webhostapp.com/scar/rest/get.php"
    urlid = id
    url = f"{urlBase}/?id={urlid}"
    # realizar la solicitud get del Api service:
    response = requests.get(url)
    # comprobar la respuesta del Api service si fue exitosa:
    if response.status_code == 200:
        datos = response.json()
        return datos
    else:
        print(f"Error de conexion al Api Service: {response.status_code}")
        return False


class ScarId:
    # metodo constructor de la clase scarId:
    def conexionApiservis(self, id):
        datos = ApiService(id)
        return datos

    def __init__(self, id):
        cs.set_appearance_mode("System")
        cs.set_default_color_theme("dark-blue")
        datos = self.conexionApiservis(id)
        if datos is False:
            Alert()

        perfil = Toplevel()
        perfil.title("PERFIL SCAR ID")
        perfil.geometry("1270x720")
        fondo = PhotoImage(file="/home/adil/PycharmProjects/pythonProject2/BC/background/scarid.png")
        dirimg = datos["foto"]
        print(dirimg)
        indicedir = dirimg.find("/")
        print(indicedir)
        foto = dirimg[indicedir+1:]
        print(foto)
        imguser = cv2.imread(filename=f'/home/adil/PycharmProjects/pythonProject2/BC/rostro/{foto}')
        imguserdim = cv2.resize(imguser, (248, 248))
        imguserdim = cv2.cvtColor(imguserdim, cv2.COLOR_BGR2RGB)
        imguserdim = Image.fromarray(imguserdim)
        img = ImageTk.PhotoImage(image=imguserdim)
        nombre = datos["nombre"]
        apellido = datos["apellido"]
        accesso = "Permitido"
        id = datos["dni_nie_pasaporte"]
        profesion = datos["profesion"]
        backgournd = Label(perfil, image=fondo)
        backgournd.place(x=0, y=0, relwidth=1, relheight=1)
        text = Label(perfil, text=f"Nombre : {nombre}", bg="white", highlightthickness=0, fg="black", font=("ITALIC", 25))
        text.place(x=520, y=320)
        text = Label(perfil, text=f"Apellido : {apellido}", bg="white", highlightthickness=0, fg="black",
                     font=("ITALIC", 25))
        text.place(x=520, y=360)
        text = Label(perfil, text=f"Profesión : {profesion}", bg="white", highlightthickness=0, fg="black",
                     font=("ITALIC", 25))
        text.place(x=520, y=410)
        text = Label(perfil, text=f"Acceso: {accesso}", bg="white", highlightthickness=0, fg="black",
                     font=("ITALIC", 25))
        text.place(x=520, y=460)
        text = Label(perfil, text=f"ID SCAR : {id}", bg="white", highlightthickness=0, fg="black",
                     font=("ITALIC", 25))
        text.place(x=520, y=510)
        lblimg = Label(perfil, image=img, border=13, background="darkblue",)
        lblimg.place(x=200, y=273)
        perfil.mainloop()


# main app:

