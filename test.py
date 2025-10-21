import tkinter as tk
from PIL import Image, ImageTk


def on_close():
    root.destroy()


# Crear una imagen con transparencia
image = Image.new("RGBA", (300, 200), (255, 255, 255, 0))
photo = ImageTk.PhotoImage(image)

# Crear la ventana principal
root = tk.Tk()
root.title("Ventana con Fondo Transparente")
root.geometry("300x200")

# Configurar la imagen como fondo
label = tk.Label(root, image=photo)
label.place(x=0, y=0, relwidth=1, relheight=1)

# Puedes agregar otros widgets encima del fondo transparente
label_text = tk.Label(root, text="¡Hola, mundo!", font=("Helvetica", 16), fg="white")
label_text.pack(pady=20)

# Configurar el botón de cierre
btn_close = tk.Button(root, text="Cerrar", command=on_close)
btn_close.pack()

# Hacer que la ventana tenga un fondo transparente
root.attributes("-transparentcolor", "white")

# Iniciar el bucle principal
root.mainloop()
