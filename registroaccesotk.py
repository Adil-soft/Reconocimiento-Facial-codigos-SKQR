import json
from tkinter import *
from tkinter import ttk

filejson = "/home/adil/PycharmProjects/pythonProject2/RegistroJsonaccesos.json"


def leerdatos():
    try:
        with open(filejson, "r+") as pf:
            datos = json.load(pf)
    except FileNotFoundError:
        print("Error: Problema de apertura del fichero json")
    except IOError:
        print("Error: Problema de entrada salida de lectura del fichero Json")
    except json.JSONDecodeError:
        print("Error: problema de decodificacion del fichero json")

    return datos


class RegistroAcceso:
    def __init__(self, persona):
        self.nombre = None
        self.apellido = None
        self.dni = None

        registro = Tk()
        registro.title("Sistema de control de Acceso con inteligencia bimodal: Registro de Acceso")
        registro.geometry("1720x700")
        # definir el encabezado de la tabla del registro de control de Acceso:
        self.cabeceratabla = ("Id", "DNI/Pasaporte", "Nombre", "Apellido", "Fecha de Acceso")
        self.camposCabesera = ["dni_nie_pasaporte", "nombre", "apellido", "FechaHoraAcceso"]
        self.encabezado = ttk.Treeview(registro, columns=self.cabeceratabla, show="headings")
        for col in self.cabeceratabla:
            self.encabezado.heading(col, text=col)
            self.encabezado.column(col, width=250)
        registro.grid_rowconfigure(0, weight=1)
        registro.grid_columnconfigure(0, weight=1)
        self.cargarRegistroAcceso(persona)
        altura = 100
        self.encabezado.pack(pady=20, side=TOP)
        registro.mainloop()

    def cargarRegistroAcceso(self, datos):
        clave = "persona"
        # Limpiar el registro:
        for fil in self.encabezado.get_children():
            self.encabezado.delete(fil)
        # cargar datos en el registro de control de acceso:
        self.encabezado.tag_configure('fuente', font=('Helvetica', 50))
        if clave in datos:
            personas = datos[clave]
            for persona in personas:
                self.encabezado.insert("", "end", values=[persona['id'],
                                                          persona['dni_nie_pasaporte'],
                                                          persona['nombre'], persona['apellido'],
                                                          persona['FechaHoraAcceso']])





#persona = leerdatos()
#r = RegistroAcceso(persona)
