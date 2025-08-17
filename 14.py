'''
Plantear una función que reciba un string en mayúsculas o minúsculas y retorne la cantidad de letras 'a' o 'A'.

'''

def recibir(palabra):
    palabra = palabra.lower()
    return sum (1 for letra in palabra if letra == 'a')
print(recibir("La Luna Es MUY grande y hermoSA"))

