'''
Crear dos listas paralelas.
En la primera ingresar los nombres de empleados y en la segunda los sueldos de cada empleado.
Ingresar por teclado cuando inicia el programa la cantidad de empleados de la empresa.
Borrar luego todos los empleados que tienen un sueldo mayor a 10000 (tanto el sueldo como su nombre)

'''
empleados = []
sueldos = []
def menu():
    while True:
        print("-----------------------------------")
        print("------- Listas Paralelas ----------")
        print("-----------------------------------")
        print("1. Ingresar empleado")
        print("2. Ingresar sueldo")
        print("3. Eliminar empleado con sueldo superior a 10000")
        print("4. Mostrar empleados")
        print("5. Salir.")
        print("")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            nombre = input("Ingresa nombre del empleado: ")
            empleados.append(nombre)
            print(f"Empleado '{nombre}' agregado correctamente.")
        elif opcion == "2":
            if not empleados:
                print("Debes de ingredar un empleado.")
            elif len(sueldos) >= len(empleados):
                print("Se han ingresado los sueldos para todos los empleados.")
            else:
                for i in range(len(sueldos), len(empleados)):
                    try:
                        sueldo = float(input(f"Ingresa el sueldo para {empleados[i]}: "))
                        sueldos.append(sueldo)
                    except ValueError:
                        print("Sueldo NO valido... Intentalo nuevamente.")
                        break
        elif opcion == "3":
            if not sueldos:
                print("No existen registros de sueldos.")
            else:
                i = 0
                eliminados = 0
                while i < len(sueldos):
                    if sueldos[i] > 10000:
                        print("Elimiando el {empleados[i]} con sueldo {sueldo[i]:.2fЄ}")
                        empleados.pop(i)
                        sueldos.pop(i)
                        eliminados += 1
                    else:
                        i += 1
                        print("No se han encontrado empleados con sueldo mayor a 10000.")
        elif opcion == "4":
            if not empleados:
                print("No hay empleados en el registro.")
            else:
                print("\nLista de los empleados: ")
                for i in range(len(sueldos)):
                    print(f"{empleados[i]} - {sueldos[i]:.2fЄ}")
                if len(empleados) > len(sueldos):
                    print("Algunos empleados no tiene sueldo.")
        elif opcion == "5":
            print("Cerrando programa...")
            break
        else:
            print("La opcion no es valida... Intentalo nuevamente.")



if __name__ == "__main__":
    menu()

menu()