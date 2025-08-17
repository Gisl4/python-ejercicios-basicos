'''
Confeccionar una función que reciba una serie de edades y me retorne la cantidad que son mayores o iguales a 18
(como mínimo se envía un entero a la función)

'''

def contador_edades(edades):
    contador = 0
    for edad in edades:   
        if edad >= 18:
            contador += 1
    return contador

resultado_contador = contador_edades([4, 18, 67, 23, 5, 7, 23, 34])   #pasandolo a lista para no usar los argumentos separados
print(f"La cantidad e mayores o iguales a 18 son: {resultado_contador}")



# Pasandolo con argumento separados
def contador_edades(*edades):   
    contador = 0
    for edad in edades:   
        if edad >= 18:
            contador += 1
    return contador

resultado_contador = contador_edades(4, 18, 67, 23, 5, 7, 23, 34)
print(f"La cantidad e mayores o iguales a 18 son: {resultado_contador}")