#!/usr/bin/python3
from tkinter import *
import requests
import cv2
from PIL import Image, ImageTk


class IniciarSesion:
    def __init__(self, ap, success_Login):
        self.login = 0
        self.successLogin = success_Login
        self.cerrarS = success_Login

        self.url = "https://adilappiam.000webhostapp.com/scar/rest/getsesion.php"
        self.fondo = PhotoImage(file="/home/adil/PycharmProjects/pythonProject2/BC/background/FONDO3.png")
        self.logo = PhotoImage(file="/home/adil/PycharmProjects/pythonProject2/BC/background/logoc5.png")

        self.app = ap
        self.app.title("Sistema De Control De Accesso  A Recintos Con Inteligencia Bimodal")
        self.app.geometry("1500x700")
        self.qr = cv2.imread(filename="/home/adil/PycharmProjects/pythonProject2/BC/background/qrapp.png")
        self.qr = cv2.resize(self.qr, (90, 90))
        self.qr = cv2.cvtColor(self.qr, cv2.COLOR_BGR2RGB)
        self.qr = Image.fromarray(self.qr)
        self.qr = ImageTk.PhotoImage(image=self.qr)

        self.background = Label(self.app, image=self.fondo)
        self.background.place(x=0, y=0, relwidth=1, relheight=1)
        self.titulo = Label(self.app, text="SCAR BIMODAL", font=("serif", 50), relief=RAISED,
                            background="royal blue", borderwidth=2, border=10)
        self.blogo = Label(self.app, image=self.logo, borderwidth=10, relief=RAISED)
        self.logoqr = Label(self.app, image=self.qr, relief=RAISED, borderwidth=10, border=3, background="royal blue")
        self.logoqr.place(x=230, y=365)
        self.blogo.place(x=50, y=50)
        # Crear un frame para el formulario de inicio de sesión
        self.frame_inicio_sesion = Frame(self.app, padx=20, pady=20, relief=RAISED, borderwidth=10, border=10)
        self.frame_inicio_sesion.place(x=500, y=280)

        # Etiquetas y entradas de texto dentro del frame
        self.etiqueta_usuario = Label(self.frame_inicio_sesion, text="Usuario:", font=("serif", 20))
        self.etiqueta_usuario.grid(row=0, column=0, sticky="w")

        self.entrada_usuario = Entry(self.frame_inicio_sesion)
        self.entrada_usuario.grid(row=0, column=1)

        self.etiqueta_contraseña = Label(self.frame_inicio_sesion, text="Contraseña:", font=("serif", 20))
        self.etiqueta_contraseña.grid(row=1, column=0, sticky="w")

        self.entrada_contraseña = Entry(self.frame_inicio_sesion, show="*")
        self.entrada_contraseña.grid(row=1, column=1)

        # Botón para iniciar sesión
        self.boton_iniciar_sesion = Button(self.frame_inicio_sesion, text="Iniciar Sesión", font=("serif", 10),
                                           borderwidth=10,
                                           command=self.validarcredenciales)
        self.boton_iniciar_sesion.grid(row=20, columnspan=20)
        self.resultadologin = Label(self.frame_inicio_sesion, text="")
        self.resultadologin.grid(row=25, columnspan=25)
        self.entrada_usuario.delete(0, END)
        self.entrada_contraseña.delete(0, END)

    def ApiService(self):
        response = requests.get(self.url)
        if response.status_code == 200:
            usuarios = response.json()
            return usuarios
        else:
            return False

    def validarcredenciales(self):
        usuarios = self.ApiService()
        usuario = self.entrada_usuario.get()
        contrasena = self.entrada_contraseña.get()
        if not usuario or not contrasena:
            self.resultadologin.config(text="Por Favor, Rellenar el formulario completo.", bg="red")
            return
        else:
            if usuarios is not False:
                for user in usuarios:
                    id = user['idorg']
                    clave = user['claveorg']
                    if id == usuario and contrasena == clave:
                        print("login correcto")
                        self.app.withdraw()
                        self.successLogin()
                        self.login = 1

        if self.login == 0:
            self.resultadologin.config(text="usuario o clave Incorrecto.")
            return


if __name__ == '__main__':
    root = Tk()


    def successLogin():
        from appprincipal import Principal
        main = Toplevel()
        mainApp = Principal(main, volverLogin)
        main.mainloop()


    def Cerrars():
        from appprincipal import Principal
        main = Toplevel()
        mainApp = Principal(main, cerrarSistema)
        main.mainloop()


    def volverLogin():
        appp = IniciarSesion(root, successLogin)
        root.deiconify()


    def cerrarSistema():
        appp = IniciarSesion(root, Cerrars)
        root.destroy()


    app = IniciarSesion(root, successLogin)
    root.mainloop()
