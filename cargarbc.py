import time
from tkinter import *
from tkinter import PhotoImage
import os
import cv2
import json
import requests
from PIL import Image, ImageTk
from ApiRestImage import apiServiceImg

escritura = False
pathBc = "/home/adil/PycharmProjects/pythonProject2/BC/rostro"


def openNewFile(nombref):
    try:
        pf = open(nombref, 'w')
        print("fichero abierto con exito")
    except FileNotFoundError:
        pf = open(nombref, "w")
        print("fichero no existe pero ha sido creado con exito")

    return pf


def writeInFile(pf, data):
    try:
        json.dump(data, pf, indent=2)
        print("fichero exito")
    except IOError:
        print("error de escritura de datos")


def onScroll(*arg):
    print("Hola mundo")


def CargarBCFicheroJson():
    # lista de personas en formato json:
    listapersonas = []
    # definir el nombre del fichero textual donde se almancenan los datos:
    nombreF = "/home/adil/PycharmProjects/pythonProject2/personaDatatext.json"
    # definir variable para controlar las veces de escritura en fichero:
    global escritura
    # definir la direccion url del Api Rest:
    urlBc = "https://adilappiam.000webhostapp.com/scar/rest/get.php"
    # Realizar la solicitud APi Rest:
    response = requests.get(urlBc)
    # Comprobar la conexion con el Api Rest:
    listbox.delete(0, END)
    if response.status_code == 200:
        print("conexion establecido con exito")
        persona = response.json()
        pf = openNewFile(nombreF)
        print(persona)
        print(pf)
        writeInFile(pf, persona)
        estado.config(text="La base de datos ha sido Cargado con exito en el fichero JSON.")
        for p in persona:
            listapersonas.append(p)
            # estado2.config(text='\n'.join(map(str, listapersonas)), wraplength=750)
            listbox.insert(END, p)
            listbox.pack(fill=BOTH)
            bc.update()
            time.sleep(1)
    else:
        print("fallo de conexion")


def salir():
    bc.quit()


def estadobc():
    listabc = []
    test = not any(os.listdir(pathBc))
    if test:
        labeltxt = "La Base de Conocimiento Del Servidor Esta Vacia"
        estado.config(text=labeltxt)
        # cargar la base de conocimiento a traves el Api Service de Imangenes desde Servidor Web
        apiServiceImg()
    else:
        rostros = os.listdir(pathBc)
        for t in rostros:
            listabc.append(t)
            # estado.config(text='\n'.join(map(str, listabc)))
            listbox.delete(0, END)
            listbox.insert(END, t)
            listbox.pack(fill=BOTH)
            bc.update()
            time.sleep(1)


def cargarBRF():
    listabc = []
    urlbc = ""
    test = not any(os.listdir(pathBc))
    if test:
        labeltxt = "La Base de Conocimiento Del Servidor Esta Vacia"
        estado.config(text=labeltxt)
    else:
        rostros = os.listdir(pathBc)
        listbox.delete(0, END)
        for face in rostros:
            urlbc = f'/home/adil/PycharmProjects/pythonProject2/BC/rostro/{face}'
            imguser = cv2.imread(filename=f'{urlbc}')
            imguserdim = cv2.resize(imguser, (240, 240))
            imguserdim = cv2.cvtColor(imguserdim, cv2.COLOR_BGR2RGB)
            imguserdim = Image.fromarray(imguserdim)
            img = ImageTk.PhotoImage(image=imguserdim)
            estado.config(image=img)
            estado.image = img
            listabc.append(urlbc)
            listbox.insert(END, urlbc)
            listbox.pack(fill=BOTH)
            # estado2.config(text='\n(SCAR APPIAM)#'.join(map(str, listabc)))
            # print(urlbc)
            bc.update()
            time.sleep(1)


def actualizarbc():
    listabc = []
    urlbc = ""
    test = not any(os.listdir(pathBc))
    if test:
        labeltxt = "La Base de Conocimiento Del Servidor Esta Vacia"
        estado.config(text=labeltxt)
    else:
        rostros = os.listdir(pathBc)
        listbox.delete(0, END)
        for face in rostros:
            urlbc = f'/home/adil/PycharmProjects/pythonProject2/BC/rostro/{face}'
            imguser = cv2.imread(filename=f'{urlbc}')
            imguserdim = cv2.resize(imguser, (240, 240))
            imguserdim = cv2.cvtColor(imguserdim, cv2.COLOR_BGR2RGB)
            imguserdim = Image.fromarray(imguserdim)
            img = ImageTk.PhotoImage(image=imguserdim)
            estado.config(image=img)
            estado.image = img
            estado.pack(side="left")
            listabc.append(urlbc)
            listbox.insert(END, urlbc)
            listbox.pack(fill=BOTH)
            # estado2.config(text='\n(SCAR APPIAM)#'.join(map(str, listabc)))
            print(urlbc)
            bc.update()
            time.sleep(1)


def borrarBc():
    lista = os.listdir(pathBc)
    listabc = []
    listbox.delete(0, END)
    for face in lista:
        path = os.path.join(pathBc, face)
        if os.path.isfile(path):
            os.remove(path)
            listabc.append(path)
            # estado2.config(text='(SCAR APPIAM)#\n Removed:'.join(map(str, listabc)))
            listbox.insert(END, path + "........ha sido eliminado")
            listbox.pack(fill=BOTH)


bc = Tk()
bc.title("Base de Conocimiento De Rostros")
bc.geometry("1720x700")
fr = Frame(bc, relief=RAISED, borderwidth=5)
fr.place(x=900, y=40)
dialog = Frame(bc, relief=RAISED, borderwidth=10, width=800, height=400, bg="white")
dialog.propagate(False)
dialog.place(x=50, y=40)
dialogtxt = Frame(bc, relief=RAISED, borderwidth=10, width=800, height=200, bg="gray")
dialogtxt.propagate(False)
dialogtxt.place(x=50, y=450)
estado = Label(dialog, font=10, background="white")
estado.place(x=10, y=20)
estado2 = Label(dialogtxt, font=10, background="white")
estado2.place(x=10, y=10)
listbox = Listbox(dialogtxt, font=10, background="white", selectmode=SINGLE)

titulo = Label(bc, text="Ventana de Dialogo", relief=RAISED, borderwidth=2)
titulo.place(x=345, y=15)
estado.config(text="La Base De Conocimiento Esta Vacia")
cargarbc = Button(fr, text="Cargar La Base DE Conocimiento", width=30, height=3, bg="green", command=cargarBRF)
actualziar = Button(fr, text="Actualziar La Base De Conocimiento", width=30, height=3, command=actualizarbc)
CargarBcFJson = Button(fr, text="Cargar Datos En JSON", width=30, height=3, bg='royal blue',
                       command=CargarBCFicheroJson)
limpiarbc = Button(fr, text="Borrar Base de Conocimiento", width=30, height=3, bg="red", command=borrarBc)
salirbc = Button(fr, text="Cerrar Base de Conocimiento", width=30, height=3, command=salir)
cargarbc.pack()
actualziar.pack()
CargarBcFJson.pack()
limpiarbc.pack()
salirbc.pack()

if __name__ == '__main__':
    bc.mainloop()
