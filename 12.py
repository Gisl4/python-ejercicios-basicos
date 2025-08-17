'''
Crea un programa para la comprobación si hemos introducido o no un email por teclado
'''

import re

class ValidarEmail:
    def __init__(self, email=""):
        self.email = email

    def solicitar_email(self):
        self.email = input("Introduce un email: ").strip()

    def espacio_vacio(self):
        return self.email == ""
    
    def espacio_valido(self):
        return bool(re.match(r"[^@]+@[^@]+\.[^@]+", self.email))
    
    def comprobar(self):
        if self.espacio_vacio():
            print("No se ha introducido email")
        elif self.espacio_valido():
            print("Email introducido correctamente", self.email)
        else:
            print("Email no valido")

def main():
    Validar = ValidarEmail()
    Validar.solicitar_email()
    Validar.comprobar()

if __name__ == "__main__":
    main()