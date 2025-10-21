from encodings.utf_8 import decode
from tkinter import *
from PIL import Image, ImageTk
import cv2


class MandoControl:
    def __init__(self, root):
        self.app = root
        self.app.title("Sistema de Control de Acceso Con Intleigencia Bimodal")
        # cargar imagen de fondo:
        self.fondo = cv2.imread(filename=f'/home/adil/PycharmProjects/pythonProject2/BC/background/fondofacqr.png')
        self.background = cv2.resize(self.fondo, (700, 400))
        self.background = cv2.cvtColor(self.background, cv2.COLOR_BGR2RGB)
        self.backdim = Image.fromarray(self.background)
        self.fondoimag = ImageTk.PhotoImage(image=self.backdim)
        self.back = Label(self.app, image=self.fondoimag)
        self.back.place(x=0, y=0, relwidth=1, relheight=1)
        self.app.geometry("700x400")
        # fijar las dimensiones de la app:
        self.app.resizable(False, False)
        self.lbfacial = Label(self.app, text="SCAR FACIAL", relief=RAISED, background="blue", font=("serife", 18), border=3)
        self.lbfacial.place(x=140, y=209)
        self.lband = Label(self.app, text="&", relief=RAISED, background="blue", font=("serife", 18), border=3)
        self.lband.place(x=360, y=209)
        self.lbqr = Label(self.app, text="SCAR SKQR", relief=RAISED, background="blue", font=("serife", 18), border=3)
        self.lbqr.place(x=450, y=209)
        self.fr = Frame(self.app, relief=RAISED, borderwidth=10, border=10, bg="blue")
        self.fr.place(x=160, y=260)
        self.btnact = Button(self.fr, text="Control de Acceso Bimodal", command=self.controlAcceso, font=("serif", 20))
        self.btnact.grid(row=0, column=0, sticky="ew")
        self.btnfin = Button(self.fr, text="Finalizar", command=self.finalizar, font=("serif", 20))
        self.btnfin.grid(row=1, column=0, sticky="ew")

    def finalizar(self):
        self.app.quit()

    def controlAcceso(self):
        from controlaccesobimodal import ControlAcceso
        ruta = Toplevel()
        mainControl = ControlAcceso(ruta)
        ruta.mainloop()


root = Tk()
mando = MandoControl(root)
root.mainloop()