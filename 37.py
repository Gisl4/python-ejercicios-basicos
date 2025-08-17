'''
Implementar 3 controles de tipo Radiobutton con las etiquetas 'Rojo', 'Verde' y 'Azul'.
Cuando se presione un botón cambiar el color de fondo del formulario.
Si consideramos que la variable ventana es un objeto de la clase Tk, si queremos que el fondo sea de color
rojo debemos llamar al método configure y en el parámetro bg indicar un string con el color a activar
("red", "green" o "blue"): bg="red"

REFERENCIA DE COLORES: https://www.delftstack.com/img/Python/python%20colors.webp

IMPORTACIÓN DE COLORES:  colorama  -->
from colorama import *
init()

Fore.color_en_mayusculas --> Cambiar color
Back.color_en_mayusculas --> Cambiar el fondo
Style.estilo_en_mayusculas --> Cambiar el estilo

Style.RESET_ALL --> reseteo de cualquier tipo de estilo para poder implementar el mío propio

'''
import tkinter as tk

ventana = tk.Tk()
ventana.title("Cambiar colore de fondo")

color_var = tk.StringVar(value="Rojo") # El valor inicial

def cambiar_color():
    color = color_var.get()
    if color == "Rojo":
        ventana.configure(bg="red")
    elif color == "Verde":
        ventana.configure(bg="green")
    elif color == "Azul":
        ventana.configure(bg="blue")

rdioOne = tk.Radiobutton(ventana, text="Rojo", variable=color_var, value="Rojo", command=cambiar_color)
rdioTwo = tk.Radiobutton(ventana, text="Verde", variable=color_var, value="Verde", command=cambiar_color)
rdioThree = tk.Radiobutton(ventana, text="Azul", variable=color_var, value="Azul", command=cambiar_color)

rdioOne.grid(column=0, row=0, sticky="W")
rdioTwo.grid(column=0, row=1, sticky="W")
rdioThree.grid(column=0, row=2, sticky="W")

ventana.configure(bg="red")
ventana.mainloop()