import tkinter as tk
from tkinter import ttk

def cargar_datos():
    # Obtener los datos de la base de datos u otra fuente
    datos = [
        ("ID1", "Nombre1", "Edad1"),
        ("ID2", "Nombre2", "Edad2"),
        # Agrega más registros según sea necesario
    ]

    # Limpiar la tabla antes de cargar nuevos datos
    for fila in tree.get_children():
        tree.delete(fila)

    # Cargar los datos en la tabla
    for registro in datos:
        tree.insert("", "end", values=registro)

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Tabla de Registros")

# Crear un Treeview con encabezados de columna
columnas = ("ID", "Nombre", "Edad")
tree = ttk.Treeview(ventana, columns=columnas, show="headings")

# Configurar los encabezados de columna
for col in columnas:
    tree.heading(col, text=col)
    tree.column(col, width=100)

# Agregar un botón para cargar datos (simulación)
boton_cargar = tk.Button(ventana, text="Cargar Datos", command=cargar_datos)
boton_cargar.pack(pady=10)

# Empaquetar el Treeview
tree.pack(pady=20)

# Iniciar el bucle principal
ventana.mainloop()
******************************

try:
    with open(fileJsonAccesos, 'r') as pf:
        datos_actuales = json.load(pf)
        if not datos_actuales:
            try:
                with open(fileJsonAccesos, "w") as pfnew:
                    json.dump(persona, pfnew, indent=2)
            except json.JSONDecodeError:
                print("error :json file error")
    try:
        os.remove(fileJsonAccesos)
        try:
            with open(fileJsonAccesos, 'w') as pf:
                datos_actuales.extend(persona)
                json.dump(datos_actuales, pf, indent=2)
        except IOError:
            print("Error IO json file")

    except Exception as error:
        print("Error : ocurrio un error para eliminar el fichero json")
except FileNotFoundError:
    try:
        with open(fileJsonAccesos, "w") as pf:
            json.dump(persona, pf, indent=2)
    except json.JSONDecodeError:
        print("error :json file error")

        *************************copia de seguridad***********************

 def RegistrarAcceso(self, persona):
        datos = {"personas": []}
        try:
            with open(fileJsonAccesos, 'r') as pf:
                datos = json.load(pf)
                os.remove(fileJsonAccesos)
                with open(fileJsonAccesos, 'w') as pfn:
                    datos["personas"].append(persona)
                    print(datos, "+++++++++++++++222222222222222222222222222222222222222222222222")
                    json.dump(datos, pfn, indent=2)
        except json.JSONDecodeError:
            try:
                with open(fileJsonAccesos, 'w') as pfnew:
                    json.dump(persona, pfnew, indent=2)
            except Exception as e:
                print("Error json file:", e)
        except FileNotFoundError:
            try:
                with open(fileJsonAccesos, 'w') as pfnew:
                    json.dump(persona, pfnew, indent=2)
            except Exception as e:
                print("Error json file:", e)