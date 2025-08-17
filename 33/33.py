'''
Escribe un programa en Python para generar 26 archivos de texto llamados A.txt, B.txt... Y así sucesivamente
hasta la Z.txt

'''
import os

def generar():
    if not os.path.exists('archivos_texto_A-Z'):
        os.makedirs('archivos_texto_A-Z')

    # aqui se generan los archivos desde A.txt hasta Z.txt
    for letra in range(ord('A'), ord('Z') + 1):
        nombre_archivo = f"archivos_texto_A-Z/{chr(letra)}.txt"
        with open(nombre_archivo, 'w') as archivo:
            archivo.write(f"Este archivo corresponde a la letra {chr(letra)}\n")
        print(f"Ealeee!!!... Archivo creado con éxito: {nombre_archivo}")

if __name__ == "__main__":
    generar()
