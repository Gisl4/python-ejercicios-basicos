from operaciones import suma, resta, multiplicacion, division, raiz_cuadrada, raiz_cubica

def menu():
    print("-------------------------------")
    print("----------CALCULADORA----------")
    print("-------------------------------")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    print("5. Raíz Cuadrada")
    print("6. Raíz Cúbica")
    print("7. Salir")
    print("")

while True:
    menu()
    opcion = input("Elige una de las 7 opción: ")

    try:
        if opcion in ["1", "2", "3", "4"]:
            a = float(input("Ingresa el primer número: "))
            b = float(input("Ingresa el segundo número: "))

            if opcion == "1":
                print("Resultado:", suma(a, b))
            elif opcion == "2":
                print("Resultado:", resta(a, b))
            elif opcion == "3":
                print("Resultado:", multiplicacion(a, b))
            elif opcion == "4":
                print("Resultado:", division(a, b))

        elif opcion in ["5", "6"]:
            a = float(input("Ingresa el número: "))

            if opcion == "5":
                print("Resultado:", raiz_cuadrada(a))
            elif opcion == "6":
                print("Resultado:", raiz_cubica(a))
        else:
            print("Error... La opcion no es valida")

        if opcion == "7":
            print("Cerrando calculadora...")
            break

    except ValueError as e:
        print("Error:", e)

    print()