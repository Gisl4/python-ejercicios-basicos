'''
Histograma de frecuencias de palabras en el que, dado un texto, genera un histograma (diccionario o gráfico) con la frecuencia de aparición de cada palabra.
'''

def histograma_frec(texto):
    texto = texto.lower()
    for caracter in ",.;:¡!¿?()[]{}\"'":
        texto = texto.replace(caracter, "")
    
    palabras = texto.split()
    histograma = {}

    for palabra in palabras:
        if palabra in histograma:
            histograma[palabra] += 1
        else:
            histograma[palabra] = 1

    return histograma

texto = "La luna es de color rosa y es muy grande!"
frecuencias = histograma_frec(texto)

for palabra, frecuencia in frecuencias.items():
    print(f"{palabra}: {frecuencia}")
