'''
Escribe una función que detecte si una frase es un palíndromo, ignorando espacios, signos de puntuación y mayúsculas/minúsculas.
'''
import re

def es_palindromo(frase: str) -> bool:
    limpio = re.sub(r'[^A-Za-z0-9]', '', frase).lower()  # <--  Quitamos espacios, signos de puntuación y todo lo que no sea alfanumérico
    return limpio == limpio[::-1]   # <-- Comprobación con la cadena invertida

if __name__ == "__main__":
    test1 = "Anita lava la tina"
    test2 = "A mamá Roma le aviva el amor"
    test3 = "Esto no es un palíndromo"

    # True
    print(f"{test1}: {es_palindromo(test1)}") 
    # True  
    print(f"{test2}: {es_palindromo(test2)}")
    # False   
    print(f"{test3}: {es_palindromo(test3)}")   
