


# Función para capturar el video desde la webcam
def capturar_video():
    global success, frame, cap, vision
    cap = cv2.VideoCapture(0)
    while cap.isOpened():
        success, frame = cap.read()
        if success is not True:
            break

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        # Convierte el cuadro de OpenCV a un objeto de imagen de PIL
        imagen_pil = Image.fromarray(frame)
        # Convierte la imagen de PIL a un objeto de imagen de Tkinter
        imagen_tk = ImageTk.PhotoImage(image=imagen_pil)
        # Muestra la imagen en un widget Label de Tkinter
        label_video.config(image=imagen_tk)
        label_video.image = imagen_tk
        app.after(10, capturar_video)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


# Crear la ventana de la aplicación
app = tk.Tk()
app.title("Webcam en Tkinter")
# Crear un widget Label para mostrar el video de la webcam
label_video = tk.Label(app)
label_video.pack(padx=30, pady=30)

# Crear un botón para iniciar la captura de video
boton_iniciar = tk.Button(app, text="Iniciar Webcam", command=capturar_video)
boton_iniciar.pack(pady=10)

# Botón para salir de la aplicación
boton_salir = tk.Button(app, text="Salir", command=app.quit)
boton_salir.pack(pady=10)

app.mainloop()
