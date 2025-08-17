'''
Confeccionar una función que reciba entre 2 y 5 enteros. La misma nos debe retornar la suma de dichos valores.
Debe tener tres parámetros por defecto.

'''

def recibir(a, b, c=0, d=0, e=0):
    return a + b + c + d + e

print(recibir(2, 4))
print(recibir(2, 4, 6))
print(recibir(2, 4, 6, 8))
print(recibir(2, 4, 6 , 8 , 10))