'''
Cargar una oración por teclado.
Mostrar luego cuantos espacios en blanco se ingresaron. Tener en cuenta que un espacio en blanco es igual a
" ", en cambio una cadena vacía es ""

'''
oracion = []

def oracion_teclado():
    return input("\nEscribe una oración: ")

oracion = oracion_teclado()
espacios = oracion.count(" ")

print(f"· La oración ingresada es: {oracion}")
print(f"· Cantidad de espacios en blanco en la oración: {espacios}")