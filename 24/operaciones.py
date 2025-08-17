'''
Crear calculadora con sumas, restas, multiplicaciones, divisiones, raíz cuadrada y raíz cúbica, separando todo en 2 archivos deferenciados

'''
import math

def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ValueError("Error... no es posible dividir entre cero")
    return a / b

def raiz_cuadrada(a):
    if a < 0:
        raise ValueError("No es posible calcular la raiz cuadrado de un numero negativo")
    return math.sqrt(a)

def raiz_cubica(a):
    return a ** (1/3) if a >= 0 else -((-a) ** (1/3))