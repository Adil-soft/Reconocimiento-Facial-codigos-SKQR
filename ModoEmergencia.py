from tkinter import *
import cv2
from PIL import Image, ImageTk


class ModoEmergenciaActivo:
    def __init__(self, activo):
        emergencia = Toplevel()
        emergencia.title("Modo De Emergencia Activo")
        emergencia.geometry("700x400")
        self.urgente = "/home/adil/PycharmProjects/pythonProject2/BC/background/emeregencia.png"
        self.backemergencia = cv2.imread(filename=self.urgente)
        self.backemeregencia = cv2.resize(self.backemergencia, (210, 200))
        self.backemeregencia = cv2.cvtColor(self.backemeregencia,
                                            cv2.COLOR_BGR2RGB)
        self.backemeregencia2 = Image.fromarray(self.backemeregencia)
        self.backemeregencia2 = ImageTk.PhotoImage(image=self.backemeregencia2)
        self.back = Label(emergencia, image=self.backemeregencia2,
                          relief=RAISED, borderwidth=10, border=9,
                          bg="blue")
        self.back.place(x=250, y=50)
        self.desactivar = Button(emergencia, text="Desactivar Modo de Eemergencia", font=("Helvetica", 20)
                                 , borderwidth=10, command=self.desactivar)
        self.desactivar.place(x=150, y=300)
        emergencia.mainloop()

    def desactivar(self, cap):
        print("desactivar contorl de Acceso")
