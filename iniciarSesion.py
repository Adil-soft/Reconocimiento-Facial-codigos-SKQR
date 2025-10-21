from tkinter import *
import json
import requests
import cv2
from PIL import Image, ImageTk
from appprincipal import *


def llamarappPrincpial():
    app = Principal(sesion)
    app.grab_set()


def iniciarSesion():
    login = 0
    url = "https://adilappiam.000webhostapp.com/scar/rest/getsesion.php"
    # realizar la solicitud Get al API:
    response = requests.get(url)
    # comprobar la respuesta del Api Service:
    if response.status_code == 200:
        usuarios = response.json()
        print(usuarios)
        idIn = entrada_usuario.get()
        clave = entrada_contraseña.get()
        if not idIn or not clave:

        else:
            for user in usuarios:
                id = user['idorg']
                user = user['claveorg']
                if id == idIn and clave == user:
                    print("login correcto")
                    sesion.withdraw()
                    # sesion.destroy()
                    # Acceso a la App principal:
                    llamarappPrincpial()
                    login = 1

        if login == 0:
            resultadologin.config(text="El Usuario insertado o la contraseña es incorrecto.", bg="red")
            return


sesion = Tk()
sesion.title("Sistema De Control De Accesso  A Recintos Con Inteligencia Bimodal")
sesion.geometry("1500x700")
fondo = PhotoImage(file="/home/adil/PycharmProjects/pythonProject2/BC/background/FONDO3.png")
logo = PhotoImage(file="/home/adil/PycharmProjects/pythonProject2/BC/background/logoc5.png")
qr = cv2.imread(filename="/home/adil/PycharmProjects/pythonProject2/BC/background/qrapp.png")
qr = cv2.resize(qr, (90, 90))
qr = cv2.cvtColor(qr, cv2.COLOR_BGR2RGB)
qr = Image.fromarray(qr)
qr = ImageTk.PhotoImage(image=qr)

background = Label(sesion, image=fondo)
background.place(x=0, y=0, relwidth=1, relheight=1)
titulo = Label(sesion, text="SCAR BIMODAL", font=("serif", 50), relief=RAISED, background="royal blue", borderwidth=2,
               border=10)
blogo = Label(sesion, image=logo, borderwidth=10, relief=RAISED)
logoqr = Label(sesion, image=qr, relief=RAISED, borderwidth=10, border=3, background="royal blue")
logoqr.place(x=230, y=365)
blogo.place(x=50, y=50)
# Crear un frame para el formulario de inicio de sesión
frame_inicio_sesion = Frame(sesion, padx=20, pady=20, relief=RAISED, borderwidth=10, border=10)
frame_inicio_sesion.place(x=500, y=280)

# Etiquetas y entradas de texto dentro del frame
etiqueta_usuario = Label(frame_inicio_sesion, text="Usuario:", font=("serif", 20))
etiqueta_usuario.grid(row=0, column=0, sticky="w")

entrada_usuario = Entry(frame_inicio_sesion)
entrada_usuario.grid(row=0, column=1)

etiqueta_contraseña = Label(frame_inicio_sesion, text="Contraseña:", font=("serif", 20))
etiqueta_contraseña.grid(row=1, column=0, sticky="w")

entrada_contraseña = Entry(frame_inicio_sesion, show="*")
entrada_contraseña.grid(row=1, column=1)

# Botón para iniciar sesión
boton_iniciar_sesion = Button(frame_inicio_sesion, text="Iniciar Sesión", font=("serif", 10), borderwidth=10,
                              command=iniciarSesion)
boton_iniciar_sesion.grid(row=20, columnspan=20)
resultadologin = Label(frame_inicio_sesion, text="")
resultadologin.grid(row=25, columnspan=25)
if __name__ == '__main__':
    sesion.mainloop()
