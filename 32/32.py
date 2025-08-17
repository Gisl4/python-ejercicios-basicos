'''
Un archivo de texto llamado "materia.txt" contiene algún texto que necesita ser mostrado de manera que
cada carácter siguientes está separado por un símbolo "#".
Escriba una definición de función para hash_display() en Python que muestre todo el contenido del
archivo "matter.txt" en el formato deseado.
Ejemplo: Si el archivo materia.txt tiene el siguiente contenido almacenado:
    EL MUNDO ES REDONDO
La función hash_display() debería mostrar el siguiente contenido:
    #E#L# #M#U#N#D#O# #E#S# #R#E#D#O#N#D#O#
    
'''
def hash_display(archivo):
    try:
        with open(archivo, 'r', encoding='utf-8') as a:
            contenido = a.read().strip()     # Leer el archivo y elminar cualquier salto de línea extra

            resultado = ""   # variable para almacenar el contenido final con los hashes

            for char in contenido:
                if char != " ":    # Si no es un espacio
                    resultado += (f"#{char}")  # Se agrega el caracter con el #
                else:
                    resultado += " "   # Los espacios se mantienen tal cual

            # El primer carácter tendrá un "#" extra al principio, se elimina
            if resultado.startswith("#"):
                resultado = resultado[1:]

                print(resultado) 

    except FileNotFoundError:
        print(f"Error, No existe el archivo {archivo}")
    except Exception as e:
        print(f"Se ha producido un error en el {e}")


hash_display('ejer_Repaso/materia.txt')