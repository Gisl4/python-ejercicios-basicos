'''
Escribe una función display_words() en Python para leer las líneas de un archivo de texto "story.txt" y
mostrar aquellas palabras que tenga menos de 4 caracteres.

'''

# FUNCTIONS ---------------------------------------------------------
def display_words(archivo):
    try:
        with open(archivo, 'r', encoding='utf-8') as a:
            contenido = a.read()          # leemos el archivo
            palabras = contenido.split() # Dividir el contenido en palabras(por espacios en blanco)
            palabras_cortas = [palabra for palabra in palabras if len(palabra) < 4]

            print(f"Palabras con menos de 4 caracteres: {palabras_cortas}")
            print(f"EL total de palabras con menos de 4 caracteres: {len(palabras_cortas)}")

    except FileNotFoundError:
        print(f"Error, No existe el archivo {archivo}.")
    except Exception as e:
        print(f"Se ha producido un error en el {archivo}, el cual es: \n {e}.")
    
# MAIN ------------------------------------------------------------
display_words('ejer_Repaso/story2.txt')
