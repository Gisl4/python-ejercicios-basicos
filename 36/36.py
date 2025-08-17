'''
Escribe un programa en Python para comprobar si un archivo especificado existe.

'''

import os

ruta_archivo = input("Introduce la ruta del archivo: ")

# Comprobacion de la existenciad el archivo
if os.path.isfile(ruta_archivo):
    print("El archivo existe.")
else:
    print("NO existe archivo.")

