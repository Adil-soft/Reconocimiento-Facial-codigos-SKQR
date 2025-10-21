from tkinter import *
from PIL import Image, ImageTk
import cv2
from callBc import CallBc


class Principal:
    def __init__(self, toplevelapp, funcion):
        self.app = toplevelapp
        self.volverLogin = funcion

        self.app.title("Sistema de Control de Accesso A Recintos Con Inteligencia Bimodal")
        self.app.geometry("1500x600")
        # obtener dimesniones originales de la App:
        self.fondo = PhotoImage(file="/home/adil/PycharmProjects/pythonProject2/BC/background/fondosc.png")
        # obtener logo de codigo QR:
        self.qr = PhotoImage(file="/home/adil/PycharmProjects/pythonProject2/BC/background/qr1.png")
        # IMPORTAR Y REDIMENSIONAR EL ICONO OFF:
        self.btnoff = cv2.imread(filename="/home/adil/PycharmProjects/pythonProject2/BC/background/off.png")
        self.btnoff = cv2.resize(self.btnoff, (40, 40))
        self.btnoff = cv2.cvtColor(self.btnoff, cv2.COLOR_BGR2RGB)
        self.btnoff = Image.fromarray(self.btnoff)
        self.icono = ImageTk.PhotoImage(image=self.btnoff)
        # Icono CERRAR SESION:
        self.sesionoff = cv2.imread(filename="/home/adil/PycharmProjects/pythonProject2/BC/background/sesionoff.png")
        self.sesionoffoff = cv2.resize(self.sesionoff, (40, 40))
        self.sesionoffoff = cv2.cvtColor(self.sesionoffoff, cv2.COLOR_BGR2RGB)
        self.sesionoffoff = Image.fromarray(self.sesionoffoff)
        self.soff = ImageTk.PhotoImage(image=self.sesionoffoff)
        # importar logo de la app:
        self.logo = cv2.imread(filename="/home/adil/PycharmProjects/pythonProject2/BC/background/logoc5.png")
        self.logo = cv2.resize(self.logo, (150, 150))
        self.logo = cv2.cvtColor(self.logo, cv2.COLOR_BGR2RGB)
        self.logo = Image.fromarray(self.logo)
        self.logo = ImageTk.PhotoImage(image=self.logo)
        self.win_width = self.app.winfo_screenwidth()
        self.win_height = self.app.winfo_screenheight()
        self.background = Label(self.app, image=self.fondo, relief=RAISED, borderwidth=20, border=10, bg="royal blue")
        self.background.place(x=0, y=0, relwidth=1, relheight=1)
        self.frprincipal = Frame(self.app, relief=GROOVE, borderwidth=10, border=10, bg="blue")
        self.frprincipal.place(x=800, y=100)
        self.bcbutton = Button(self.frprincipal, text="Base de Conocimiento", font=("serif", 20),
                               command=self.baseConocimiento, activebackground="royal blue")
        self.bcbutton.grid(row=1, column=0, sticky="ew")
        self.controlbutton = Button(self.frprincipal, text="Control de Accesso", font=("serif", 20),
                                    activebackground="royal blue")
        self.controlbutton.grid(row=2, column=0, sticky="ew")
        self.controlbutton = Button(self.frprincipal, text="Cerrar sesión  ", image=self.soff, compound="right",
                                    command=self.cerrarSesion,
                                    font=("serif", 20),
                                    activebackground="royal blue")
        self.controlbutton.grid(row=3, column=0, sticky="ew")

        self.buttonsalir = Button(self.frprincipal, text="Cerrar Sistema", image=self.icono, compound="right",
                                  command=self.cerrarSitema, font=("serif", 20), activebackground="royal blue")
        self.buttonsalir.grid(row=4, column=0, sticky="ew")
        self.foottitle = Label(self.app, text="SCAR CON INTELIGENCIA BIMODAL", relief=RAISED, font=("serif", 30),
                               background="royal blue", borderwidth=10)
        self.foottitle.place(x=350, y=520)
        self.lg = Label(self.app, image=self.logo, relief=RAISED, borderwidth=5)
        self.lg.place(x=100, y=520)

    def baseConocimiento(self):
        root = Toplevel()
        bc = CallBc(root)
        root.mainloop()

    def cerrarSesion(self):
        self.app.destroy()
        self.volverLogin()

    def cerrarSitema(self):
        self.app.quit()
        self.app.quit()
        self.app.quit()



