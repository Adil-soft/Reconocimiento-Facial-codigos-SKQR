from tkinter import *
import pygame


# definir funcion de sonido beep de la alerta:
def Beep():
    pygame.mixer.init()
    alert = pygame.mixer.Sound("/home/adil/PycharmProjects/pythonProject2/alert sound/beep-beep-6151.mp3")
    alert.play()
    pygame.time.delay(1000)


def onclose(app):
    app.destroy()


class Alert:
    # metodo constructor de la clase Alerta:
    def __init__(self):
        app = Toplevel()
        app.title("Alerta Acceso Denegado")
        app.geometry("1270x720")
        fondo = PhotoImage(file="/home/adil/PycharmProjects/pythonProject2/font/adenegado.png")
        denegado = "Acceso Denegado"
        backgournd = Label(app, image=fondo)
        backgournd.place(x=0, y=0, relwidth=1, relheight=1)
        for i in range(3):
            Beep()
        app.mainloop()
        app.protocol("WM_DELETE_WINDOW", onclose)

# main app:
