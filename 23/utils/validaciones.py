# validaciones.py --> define las validaciones a realizar en la entrada de datos

# IMPORTS -----------------------------------------------------------
import re

# FUNCTIONS -----------------------------------------------------------
def validar_nombre(nombre):
    return bool(nombre.strip())   # evitamos que introduzcan espacios en blanco o dejan vacio el nombre

def validar_telefono(telefono):
    return telefono.isdigit() and len(telefono) >= 7 and len(telefono) == 9    # isdigit --> comprueba si hay o no dígitos en el string

def validar_email(email):
    if not email:
        return True
    return re.match(r"[^@]+[@][^@]+\.[^@]+",email) # si tiene coincidencia con el patrón marcado