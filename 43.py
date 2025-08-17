'''
Implementa el clásico juego del ahorcado. El usuario debe adivinar la palabra letra por letra, con un número limitado de intentos.

· Sistema de comprobación, si la palabra que ingresa el jugar es la seleccionada, en caso contrario dira que no y continua el juego.
Introducir una lista y asi comprobar que esa palabra este, si la pabra que ingresa el jugador esta Gana
· Sistema de puntuaciones

aleatorio_palabras = ["encapsulamiento", "depurador", "paradigma", "algoritmo", "Framework", "Middleware"]
'''
# IMPORTS -------------------------------------------------------------------------------------------------
import time
import random
import os

# FUNCTIONS -----------------------------------------------------------------------------------------------
puntuajeGanador = []
puntuajePerdedor = []
intentos = []

palabras_juego = ["encapsulamiento", "depurador", "paradigma", "algoritmo", "framework", "middleware"]

def sumaTotal(lista):
    return sum(lista)

# Funciones para el dibujo del ahorcado
def mostrar_dibujo(fallos):
    dibujos = [
        """
        .____.
        |    ▌
        |
        |
        |
        |
        |
        |""",
        """
        .____.
        |    ▌
        |    0
        |
        |
        |
        |
        |""",
        """
        .____.
        |    ▌
        |    0
        |    |
        |
        |
        |
        |""",
        """
        .____.
        |    ▌
        |    0
        |   -|
        |
        |
        |
        |""",
        """
        .____.
        |    ▌
        |    0
        |   -|-
        |
        |
        |
        |""",
        """
        .____.
        |    ▌
        |    0
        |   -|-
        |   /
        |
        |
        |""",
        """
        .____.
        |    ▌
        |    0
        |   -|-
        |   / \\
        |
        |
        |"""
    ]
    os.system("cls" if os.name == "nt" else "clear")
    print(dibujos[fallos])
    print("-----------------------------")

# Juego principal
def ahorcado():
    palabra = random.choice(palabras_juego).lower()
    intentos_restantes = 6
    fallos = 0

    while True:
        mostrar_dibujo(fallos)
        intento = input("Adivina la palabra completa: ").lower().strip()

        if intento == palabra:
            print("¡Felicidades! Has adivinado la palabra correctamente.")
            puntuajeGanador.append(1)
            intentos.append(1)
            break
        else:
            print("Incorrecto.")
            fallos += 1
            intentos.append(1)

        if fallos >= 6:
            mostrar_dibujo(fallos)
            print(f"Has perdido. La palabra era: {palabra}")
            puntuajePerdedor.append(1)
            break

    time.sleep(3)
    mostrar_menu_final()

# Palabras posibles
def posibles():
    os.system("cls" if os.name == "nt" else "clear")
    print("Posibles palabras:")
    for palabra in palabras_juego:
        print(f"· {palabra}")
    input("Presiona Enter para volver al menú...")
    main()

def mostrar_menu_final():
    print("---------------------------")
    print("XXXXXXXX GAME OVER XXXXXXXX")
    print("---------------------------")
    print(f"Partidas Ganadas: {sumaTotal(puntuajeGanador)}")
    print(f"Partidas Perdidas: {sumaTotal(puntuajePerdedor)}")
    print(f"Intentos Totales: {sumaTotal(intentos)}")
    print("---------------------------")
    time.sleep(2)
    main()

def main():
    while True:
        try:
            os.system("cls" if os.name == "nt" else "clear")
            print("--------------------")
            print("----- AHORCADO -----")
            print("1. Jugar")
            print("2. Ver palabras posibles")
            print("3. Salir")
            print("--------------------")
            opcion = int(input("Selecciona una opción: "))
            if opcion == 1:
                ahorcado()
                break
            elif opcion == 2:
                posibles()
                break
            elif opcion == 3:
                mostrar_menu_final()
                break
            else:
                print("Opción inválida.")
        except ValueError:
            print("Ingresa un número válido.")
            time.sleep(1)

# MAIN -------------------------------------------------------------
main()
