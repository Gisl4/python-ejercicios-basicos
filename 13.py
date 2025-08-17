'''
Confeccionar una función que calcule la superficie de un rectángulo y la retorne, la función recibe como parámetros los valores de dos de sus lados

'''
def superficie(lado1, lado2):
    superficie = lado1 * lado2
    return superficie

sup = superficie(9, 2)
print(f"La superficie del rectangulo es: {sup}")