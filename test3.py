from tkinter import *
from tkinter import messagebox


class CustomDialog(Controlaccess):
    def __init__(self, parent, message):
        super().__init__(parent)
        self.title("Activar Estado de Emergencia")
        self.geometry("850x250")

        # Etiqueta con el mensaje
        label = Label(self, text=message, font=("Helvetica", 18))
        label.pack(padx=50, pady=50)
        # Button Aceptar
        fr = Frame(self, borderwidth=5, width=3, relief=RAISED)
        fr.pack(padx=40, pady=40)
        btn_aceptar = Button(fr, text="Aceptar", width=20, command=self.aceptar)
        btn_aceptar.pack(side="left")
        # Button cancelar:
        btn_cancelar = Button(fr, text="Cancelar", width=20, command=self.cancelar)
        btn_cancelar.pack(side="right")

    def aceptar(self):
        # Lógica a ejecutar cuando se presiona Aceptar
        print("Aceptar")
        btn_mostrar_dialogo.config(text="Desactivar Emergencia", bg="green")
        self.destroy()

    def cancelar(self):
        # Lógica a ejecutar cuando se presiona Cancelar
        print("Cancelar")
        self.destroy()


def mostrar_cuadro_dialogo():
    dialogo = CustomDialog(root, "¿Desea usted continuar con la activación del modo de emergencia?")
    root.wait_window(dialogo)

************
self.btnModoEmergencia.config(
    command=lambda: self.activarEmergencia() if self.peligro is False else self.activo.set(True))
btntexto = self.btnModoEmergencia.cget("text")
if btn_aceptar_hija.get() == "button ha sido presionado" and btntexto == "Modo Emergencia":
    print("++++++++++++++++++++++++++++++++++xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", btn_aceptar_hija.get())
    self.btnModoEmergencia.config(text="Desactivar Emergencia", bg="green")
    self.peligro.set(True)
elif btntexto == "Desactivar Emergencia" and self.peligro is True:
    self.btnModoEmergencia.config(text="Modo Emergencia", bg="red")
    self.peligro = False

