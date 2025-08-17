'''
Generador de expresiones regulares simples que, dado un patrón como "<letra><3 dígitos><letra>", genera expresiones regulares y verifica si una cadena lo cumple.
'''
import re

def genera(patron):
    """
    Convierte un patrón como '<letra><3 dígitos><letra>' en una expresión regular.
    """
    mapa = {
        '<letra>': r'[A-Za-z]',
        '<dígito>': r'\d',
        '<3 dígitos>': r'\d{3}',
        '<2 letras>': r'[A-Za-z]{2}',
        '<espacio>': r'\s',
        '<letra mayúscula>': r'[A-Z]',
        '<letra minúscula>': r'[a-z]',
    }

    regex = patron
    for clave, valor in mapa.items():
        regex = regex.replace(clave, valor)

    return f'^{regex}$'  # Coincidencia exacta de toda la cadena

def verificar_cadena(cadena, patron):
    """
    Verifica si la cadena cumple con el patrón dado.
    """
    regex = genera(patron)
    return re.match(regex, cadena) is not None


patron = "<letra><3 dígitos><letra>"
cadena = "A123Z"

generada = genera(patron)
print("Expresión regular generada:", generada)
print("¿Cumple la cadena el patrón?:", verificar_cadena(cadena, patron))
