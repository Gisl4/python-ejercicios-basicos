'''
Crea un programa que lea un archivo CSV y permita realizar consultas como: promedio de una columna, buscar registros con ciertos valores, etc.
'''

import tkinter as tk
from tkinter import filedialog, messagebox
import csv
import os

class CSVApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Consulta de CSV")
        self.datos = []

        # Botón para cargar -> CSV
        self.boton_cargar = tk.Button(root, text="Cargar CSV", command=self.cargar_csv)
        self.boton_cargar.pack(pady=5)

        # Para mostrar resultados
        self.texto = tk.Text(root, height=20, width=100)
        self.texto.pack(pady=5)

        # La entrada de la columna del promedio
        self.entrada_promedio = tk.Entry(root)
        self.entrada_promedio.pack()
        self.boton_promedio = tk.Button(root, text="Calcular Promedio", command=self.mostrar_promedio)
        self.boton_promedio.pack(pady=5)

        # Las entradas de la búsqueda
        self.entrada_columna = tk.Entry(root)
        self.entrada_columna.insert(0, "Columna")
        self.entrada_columna.pack()

        self.entrada_valor = tk.Entry(root)
        self.entrada_valor.insert(0, "Valor")
        self.entrada_valor.pack()

        self.boton_buscar = tk.Button(root, text="Buscar Registros", command=self.buscar_registros)
        self.boton_buscar.pack(pady=5)

    def cargar_csv(self):
        archivo = os.path.join(os.path.dirname(__file__), "datos.csv")
        if not os.path.exists(archivo):
            messagebox.showerror("Error", f"No se encontró el archivo '{archivo}' en la carpeta actual.")
            return

        with open(archivo, newline='', encoding='utf-8') as f:
            lector = csv.DictReader(f)
            self.datos = list(lector)

        self.texto.delete(1.0, tk.END)
        for fila in self.datos:
            self.texto.insert(tk.END, str(fila) + "\n")
        messagebox.showinfo("Éxito", f"Archivo '{archivo}' cargado con {len(self.datos)} registros.")

    def mostrar_promedio(self):
        columna_usuario = self.entrada_promedio.get().strip().lower()

        # Se va a buscar la columna coincidente (ignorando mayúsculas/minúsculas)
        columnas = self.datos[0].keys()
        columna_real = None
        for col in columnas:
            if col.strip().lower() == columna_usuario:
                columna_real = col
                break

        if not columna_real:
            messagebox.showerror("Columna no encontrada", f"No existe la columna '{columna_usuario}'. Las disponibles son: {', '.join(columnas)}")
            return

        try:
            valores = [float(fila[columna_real]) for fila in self.datos if fila[columna_real].strip() != ""]
            if not valores:
                raise ValueError("No hay valores numéricos.")
            promedio = sum(valores) / len(valores)
            messagebox.showinfo("Promedio", f"Promedio de '{columna_real}': {promedio:.2f}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo calcular el promedio.\n{e}")


    def buscar_registros(self):
        columna = self.entrada_columna.get().strip()
        valor = self.entrada_valor.get().strip()
        if not columna or not valor:
            messagebox.showwarning("Advertencia", "Por favor, completa la columna y el valor.")
            return
        try:
            resultados = [fila for fila in self.datos if fila[columna] == valor]
            self.texto.delete(1.0, tk.END)
            for fila in resultados:
                self.texto.insert(tk.END, str(fila) + "\n")
            messagebox.showinfo("Resultado", f"Se encontraron {len(resultados)} registros.")
        except KeyError:
            messagebox.showerror("Error", f"La columna '{columna}' no existe.")

# MAIN

if __name__ == "__main__":
    root = tk.Tk()
    app = CSVApp(root)
    root.mainloop()
