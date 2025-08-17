'''
Histograma de frecuencias de palabras en el que, dado un texto, genera un histograma (diccionario o gráfico) con la frecuencia de aparición de cada palabra.
'''
import matplotlib.pyplot as plt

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

def grafica_histograma(histograma):
    palabras = list(histograma.keys())
    frecuencias = list(histograma.values())

    plt.figure(figsize=(10, 5))
    plt.bar(palabras, frecuencias, color='red')
    plt.xlabel('Palabras')
    plt.ylabel('Frecuencia')
    plt.title('Histograma de Frecuencias de Palabras')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

grafica_histograma(frecuencias)
