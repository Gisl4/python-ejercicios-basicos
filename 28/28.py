'''
Escribe una función para contar el número de líneas de un archivo de texto "historia.txt" inventando:
ejemplo --> si el archivo es "story.txt" contiene las siguientes líneas:
    Un niño jugando por allí
    Hay un parque infantil
    Un avión está en el cielo
    El cielo es rosa
    La contraseña puede contener números y letras
    El resultado debe ser 5
    
'''
# FUNCTIONS ---------------------------------------------------------
def contar(archivo):
    try:
        with open(archivo, 'r', encoding='utf-8') as a:
            lineas = a.readlines()  # Usamos 'a' en vez de 'archivo'
            return len(lineas)
    except FileNotFoundError:
        return(f"El archivo {archivo} no ha sido encontrado.")

# MAIN ------------------------------------------------------------
archivo = "ejer_Repaso/story.txt"
print(contar(archivo))