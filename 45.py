'''
Simula el lanzamiento de uno o más dados y lleva la cuenta de cuántas veces se repite cada resultado.
'''
import tkinter as tk
from tkinter import ttk
import random
from collections import defaultdict
import matplotlib.pyplot as plt  # pip install matplotlib
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def lanzar_dados(num_dados, num_lanzamientos):
    resultados = defaultdict(int)
    for _ in range(num_lanzamientos):
        suma = sum(random.randint(1, 6) for _ in range(num_dados))
        resultados[suma] += 1
    return resultados

def simular():
    try:
        num_dados = int(entry_dados.get())
        num_lanzamientos = int(entry_lanzamientos.get())
    except ValueError:
        resultado_label.config(text="Por favor, ingresa números válidos.")
        return

    resultados = lanzar_dados(num_dados, num_lanzamientos)

    # Se borra el gráfico anterior
    for widget in frame_grafico.winfo_children():
        widget.destroy()

    # Aquí hago la creación de la figura de matplotlib
    fig, ax = plt.subplots(figsize=(6,4))
    x = sorted(resultados.keys())
    y = [resultados[k] for k in x]
    ax.bar(x, y)
    ax.set_title(f"Resultados de {num_lanzamientos}")
    ax.set_xlabel("Suma de dados")
    ax.set_ylabel("Frecuencia")

    # Pinta el gráfico en tkinter
    canvas = FigureCanvasTkAgg(fig, master=frame_grafico)
    canvas.draw()
    canvas.get_tk_widget().pack()

    resultado_label.config(text="Simulación completa")


ventana = tk.Tk()  # Ventana principal
ventana.title("Simulador de Dados")

ttk.Label(ventana, text="Número de dados: ").pack()
entry_dados = ttk.Entry(ventana)
entry_dados.insert(0, "2")
entry_dados.pack()

ttk.Label(ventana, text="Número de lanzamientos: ")
entry_lanzamientos = ttk.Entry(ventana)
entry_lanzamientos.insert(0, "100")
entry_lanzamientos.pack()

ttk.Button(ventana, text="Lanzar dados", command=simular).pack(pady=10)  # Bóton de lanzar

resultado_label = ttk.Label(ventana, text="")
resultado_label.pack()

frame_grafico = ttk.Frame(ventana)  # Ventana del gráfico 
frame_grafico.pack()

ventana.mainloop()