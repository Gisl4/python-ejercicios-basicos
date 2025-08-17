'''
Escribe un programa en Python para calcular la frecuencia de todas las palabras de un archivo txt inventado.

isalnum():
    · El método isalnum() devuelve True si la cadena esta formada únicamente por caracteres alfanuméricos, False de lo contrario. Caracteres como @ o & no son alfanumericos.

'''
# contar la frecuencia de cada palabra en un archivo de texto, los args es "contador"
# contador  -->  es la ruta del texto
# returns --> diccionario en el que las claves son las palabras y los valores son sus frecuencias
# dic -> diccionario

def contar_palabras(contador):
    try:
        with open(contador, 'r', encoding='utf-8') as archivo:
            texto = archivo.read()
            palabras = texto.lower().split()   # convertir a minuscular y dividir en palabras

            # La creacion del diccionario en donde se van a contar las palabras 
            frecuencia_palabras = {}
            for palabra in palabras:
                palabra = ''.join(caracter for caracter in palabra if caracter.isalnum()) # eliminar los signos de puntuación y los caracteres especiales
                if palabra:
                    frecuencia_palabras[palabra] = frecuencia_palabras.get(palabra, 0) + 1
            return frecuencia_palabras
    except FileNotFoundError:
        return ("Error, El archivo NO se ha encontrado.")

contador = 'ejer_Repaso/35/frecuencia_palabras.txt'
 
frecuencia = contar_palabras(contador)

if isinstance(frecuencia, dict):
    for palabra, cuenta in frecuencia.items():
        print(f"{palabra}: {cuenta}")
else:
    print(frecuencia)  