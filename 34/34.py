'''
Escribe un programa en Python para añadir texto a un archivo y mostrar el texto en python.txt inventado

'''

import os

def inventado():
    archivo = 'ejer_Repaso/34/python.txt'

    texto = input("Ingresa el texto a añadir: ")     # Peditición al usuario de añadir texto

    with open(archivo, 'a', encoding='utf-8') as f:     # Añadir el texto al archivo (modo 'a' de append)
        f.write(texto + '\n')       # Guarda el texto en el archivo, no lo muestra en pantalla

    print("\n \n Contenido actual: ")      # Se muestrar el contenido del archivo
    with open(archivo, 'r', encoding='utf-8') as f:
        print(f.read())

inventado()