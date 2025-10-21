import cv2
from tkinter import *


bcFaces ="/home/adil/PycharmProjects/pythonProject2/BC/rostro"

perfil = Tk()
perfil.title("PERFIL SCAR APPIAM")
perfil.geometry("1280x720")
#datos de persona:
#fichero = open(datos.txt)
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
#UserImg = images[PosUserImg]

#ImgUser = Image.fromarray(UserImg)
ImgUser = cv2.imread(f"{bcFases}/{user}.jpeg")
ImgUserdim= cv2.resize(ImgUser, (300, 300))
ImgUserdim = cv2.cvtColor(ImgUserdim, cv2.COLOR_RGB2BGR)
ImgUserdim = Image.fromarray(ImgUserdim)
IMG = ImageTk.PhotoImage(image=ImgUserdim)
lblImgUser.configure(image=IMG)
lblImgUser.image = IMG
perfil.mainloop()



from tkinter import *


import customtkinter as cs


class ScarId:
    # metodo constructor de la clase scarId:
    def __init__(self):
        cs.set_appearance_mode("System")
        cs.set_default_color_theme("blue")
        app = cs.CTk()
        app.title("PERFIL SCAR ID")
        app.geometry("1270x720")
        app.mainloop()
        # widgets:


# main app:
perfil = ScarId()

"""self.textnombre = Label(app, text=f"Nombre: {nombre}", font=("Arial", 20))
       self.textnombre.place(x=580, y=50)
       self.textapellido = Label(app, text=f"Apellido: {apellido}", font=("Arial", 20))
       self.textapellido.place(x=580, y=80)
       self.textdid = Label(app, text=f"ID:{id}", font=("Arial", 20))
       self.textdid.place(x=580, y=120)"""
