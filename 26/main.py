'''
ARCHIVO MAIN
Declarar una clase Cuenta y dos subclases CajaAhorro y PlazoFijo.
Definir los atributos y métodos comunes entre una caja de ahorro y un plazo fijo y agruparlos en la
clase Cuenta.
Una caja de ahorros y un plazo fijo tienen un nombre de titular y un montante.
Un plazo fijo añade un plazo de imposición en días y una tasa de interés.
Hacer que la caja de ahorro no genera intereses.
En el bloque principal del programa definir un objeto de la clase CajaAhorro y otro de la clase PlazoFijo.

ARCHIVO OPERACIONES
Declarar una clase Cuenta y dos subclases CajaAhorro y PlazoFijo.
Definir los atributos y métodos comunes entre una caja de ahorro y un plazo fijo y agruparlos en la
clase Cuenta.
Una caja de ahorros y un plazo fijo tienen un nombre de titular y un montante.
Un plazo fijo añade un plazo de imposición en días y una tasa de interés.
Hacer que la caja de ahorro no genera intereses.
En el bloque principal del programa definir un objeto de la clase CajaAhorro y otro de la clase PlazoFijo.

'''
from operaciones import CajaAhorro, PlazoFijo

def mostrar_menu():
    while True:
        print("-------------------------------------")
        print("---------- MENÚ DE CUENTAS ----------")
        print("-------------------------------------")
        print("1. Crear Caja de ahorro")
        print("2. Crear Plazo fijo")
        print("3. Salir")
        print("")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear_caja()
        elif opcion == "2":
            crear_plazo()
        elif opcion == "3":
            print("Saliendo del programa.")
            break
        else:
            print("Opción inválida. Intente nuevamente.")

def crear_caja():
    nombre = input("Introduce el nombre del titular: ")
    monto = float(input("Introduce el monto inicial: "))
    caja = CajaAhorro(nombre, monto)
    print("\nDatos de la Caja de ahorro: ")
    caja.mostrar_datos()
    print(f"Intereses generados: {caja.calcular_interes()}")

def crear_plazo():
    nombre = input("Introduce el nombre del titular: ")
    monto = float(input("Ingrese el monto: "))
    plazo_dias = int(input("Ingrese el plazo en días: "))
    tasa_interes = float(input("Ingrese la tasa de interés (ejemp: 0.05 para 5%): "))
    plazo = PlazoFijo(nombre, monto, plazo_dias, tasa_interes)
    print("\nLos datos del plazo fijo: ")
    plazo.mostrar_datos()
    print(f"Interés generado: {plazo.calcular_intereses()}")

if __name__ == "__main__":
    mostrar_menu()
