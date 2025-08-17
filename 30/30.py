'''
Escribe una función en Python para leer líneas de un archivo de texto "notas.txt".
Su función debe encontrar y mostrar la aparición de la palabra "el".

'''
def leer(archivo):
    try:
        with open(archivo, 'r', encoding='utf-8') as a:
            contenido = a.read().lower()
            palabra = "el"
            veces = contenido.split().count(palabra)
            return (f"La palabra {palabra} aparece {veces} veces en el archivo")
    except FileNotFoundError:
        return(f"El archivo {archivo} no ha sido encontrado.")

# MAIN ------------------------------------------------------------
archivo = "ejer_Repaso/notas.txt"
print(leer(archivo))