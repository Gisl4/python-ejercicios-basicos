'''

Validación de contraseñas seguras: Crea una función que valide si una contraseña es segura. Debe tener al menos 8 caracteres, una mayúscula, una minúscula, un número y un carácter especial.

'''

import re

def contrasena_segura(contrasena):
    if len(contrasena) < 8:
        return False
    if not re.search(r'[A-Z]', contrasena):
        return False
    if not re.search(r'[a-z]', contrasena):
        return False
    if not re.search(r'\d', contrasena):  # <- Aquí estaba el problemita
        return False
    if not re.search(r'[!@#$%^&*()_+\-=\[\]{};:\'",.<>/?\\|`~]', contrasena):
        return False
    return True

if __name__ == "__main__":
    contrasenas_prueba = [
        "abc",                     # contraseña muy corta
        "Abcdefgh",                # contraseña falta número y símbolo
        "Abcdefg1",                # contraseña falta símbolo
        "Abcdefg1!",               # contraseña válida
        "abcdefg1!",               # contraseña falta mayúscula
        "ABCDEFG1!"                # contraseña falta minúscula
    ]

    for pwd in contrasenas_prueba:
        print(f"{pwd}: {'Segura' if contrasena_segura(pwd) else 'Insegura'}")