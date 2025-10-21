import matplotlib.pyplot as plt
import numpy as np
from tkinter import *
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (FigureCanvasTkAgg,
                                               NavigationToolbar2Tk)
figure, aux = plt.subplots()
x = [2, 4, 6]
y = [4, 2, 9]
aux.plot(x, y)
aux.fill_between(x, y)
plt.show()

win = Tk()
win.title("grafica detector de movimientos")
figura = Figure(figsize=(2, 2), dpi=100)
plot1 = figura.add_subplot(111)
plot1.plot(y)
canvas = FigureCanvasTkAgg(figura, master=win)
canvas.draw()
canvas.get_tk_widget().pack()
win.geometry("500x500")
win.mainloop()