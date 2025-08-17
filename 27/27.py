'''
Escribe una función en Python para leer el contenido de un archivo de texto "poema.txt" inventando, línea
por línea y mostrar el mismo en pantalla

'''

with open('ejer_Repaso/poema.txt', 'w', encoding="utf-8") as fichero:
    # lista con elementos
    poema = [
        "En el bosque profundo, un conejo saltó,",
        "La tortuga tranquila en su camino avanzó.",
        "El oso roncaba bajo un árbol de pino,",
        "Y el panda observaba el cielo divino."
    ]

    # Insertamos cada elemento en una línea
    for linea in poema:
        fichero.write(linea + "\n")  # se inserta el elemento que corresponda y le añde un salto de línea


# Leemos el archivo y lo mostramos en pantalla
with open('ejer_Repaso/poema.txt', 'r', encoding="utf-8") as fichero:
    # Leemos el archivo línea por línea
    for linea in fichero:
        print(linea, end='')  # "end=''" evitamos agregar un salto de línea extra