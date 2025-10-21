import tkinter as tk
from tkinter import ttk
import threading
import time

def cargar_datos():
    # Simula la carga de datos (puedes reemplazar esto con tu lógica real de carga de datos)
    for i in range(100):
        time.sleep(0.05)
        progress_var.set(i + 1)
        root.update_idletasks()

    # Cierra la ventana después de cargar los datos
    loading_window.destroy()

def mostrar_ventana_loading():
    global loading_window
    loading_window = tk.Toplevel(root)
    loading_window.title("Cargando datos...")

    # Centra la ventana de carga en la pantalla
    loading_window.geometry("+%d+%d" % (root.winfo_rootx() + 50, root.winfo_rooty() + 50))

    # Etiqueta en la ventana de carga
    label = tk.Label(loading_window, text="Cargando datos, por favor espere...", padx=20, pady=10)
    label.pack()

    # Barra de progreso en la ventana de carga
    progress_bar = ttk.Progressbar(loading_window, length=300, mode="determinate", variable=progress_var)
    progress_bar.pack(pady=10)

    # Inicia un hilo para cargar datos mientras se muestra la ventana de carga
    threading.Thread(target=cargar_datos).start()

# Configuración de la ventana principal
root = tk.Tk()
root.title("Tkinter Loading Window")

# Variable para actualizar la barra de progreso
progress_var = tk.IntVar()

# Botón para iniciar la carga de datos
btn_cargar = tk.Button(root, text="Cargar Datos", command=mostrar_ventana_loading)
btn_cargar.pack(pady=20)

root.mainloop()


++++++++++++++

texto = ["Modo de códigos SKQR", " se encuentra Activado"]
                posx1 = 50
                posy1 = 75
                for t in texto:
                    cv2.putText(frame, t, (posx1, posy1), cv2.FONT_HERSHEY_SIMPLEX,
                                0.5, (255, 255, 255), 1, cv2.LINE_AA)
                    posx1 = 80
                    posy1 = 105

+++++
if self.accesosqkr is not True and self.modoskqr is True and self.countmodoskqr < 1:
    self.AccesoNoAutorizadoSKQR()
    self.countmodoskqr = self.countmodoskqr + 1


    -----------------
    for code in codigos:
        datos_bytes = code.data.decode("utf-8")
        if datos_bytes is not None:
            return datos_bytes, code
        else:
            return None, None

        ++++++++++++++++++++++

    if self.skqrAux == "":
        self.skqrAux = self.SKQR
        securityKey = SecurityKey(30, int(self.SKQR))
        SKQR = securityKey.generadorsk()
        self.updateskqr(idPersona, SKQR)
        # update el codigo skqr en la API REST:
        self.semaforoRojo = False
        self.modofacial = True
        self.skqractualizado = True
    if self.skqrAux != self.SKQR:
        securityKey = SecurityKey(30, int(self.SKQR))
        SKQR = securityKey.generadorsk()
        self.updateskqr(idPersona, SKQR)
        # update el codigo skqr en la API REST:
        self.semaforoRojo = False
        self.modofacial = True
        self.skqrAux = ""
        self.skqractualizado = True
    if self.skqrAux == self.SKQR:
        self.semaforoRojo = False
        self.modofacial = True
    else:
        self.skqractualizado = False

++++++++++++++++++++++++
# obtener el valor de la clave ID a partir del codigo SKQR:
if isinstance(self.SKQR, int):
    idPersona = str(self.SKQR % self.modulo)
    print("idppersonaaaaaaaaaaaaaaaa::::::::::::::", idPersona)
else:
    idPersona = str(self.SKQR)
    print("idppersonaaaaaaaaaaaaaaaa::::::::::::::2222222", idPersona)
