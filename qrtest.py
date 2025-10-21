import cv2
import tkinter as tk
from tkinter import Label
import qrcode
from PIL import Image, ImageTk
import pyzbar.pyzbar as pycode


class QRCodeScanner:
    def __init__(self, root):
        self.root = root
        self.root.title("QR Code Scanner")

        self.cap = cv2.VideoCapture(0)
        self.qr_code_data = ""

        self.label = Label(root, text="Escaneando código QR...")
        self.label.pack(pady=10)

        self.canvas = tk.Canvas(root, width=640, height=480)
        self.canvas.pack()

        self.update()

    def update(self):
        _, frame = self.cap.read()

        datos = self.detect_qr_code(frame)
        print(datos)

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image = Image.fromarray(frame)
        photo = ImageTk.PhotoImage(image=image)

        self.canvas.create_image(0, 0, anchor=tk.NW, image=photo)
        self.canvas.photo = photo

        self.root.after(10, self.update)

    def detect_qr_code(self, frame):
        # obtener el array de datos del codigo SKQR capturado:
        codigos = pycode.decode(frame)
        for code in codigos:
            # obtener las cordenadas del cuadro delimitador del codigo capturado:
            (x, y, z, t) = code.rect
            # dibujar el cuadro identificador del codigo capturado:
            cv2.rectangle(frame, (x, y), (x+z, y+t), (0, 0, 255), 2)
            # obtener el dato en byes del codigo y decodificarlo al formatu utf-8:
            datos_byes = code.data.decode("utf-8")
            if datos_byes is not None:
                return datos_byes
            else:
                return None




    def show_qr_code_data(self):
        qr_code_label = Label(self.root, text=f"QR Code Data: {self.qr_code_data}")
        qr_code_label.pack()


if __name__ == "__main__":
    root = tk.Tk()
    app = QRCodeScanner(root)
    root.mainloop()
