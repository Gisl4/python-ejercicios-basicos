'''
Crear un menú en el que realicemos las tareas más típicas con las listas:
    - crear --> lista = []
    - añadir elemento/s --> lista.append(valor) // lista.extend(valor)
    - borrar elemento/s --> lista.remove(valor) // lista.pop para el último valor de la lista // del lista(posición)
    - borrar lista --> (todos los elementos) lista.clear()
    - ordenar elementos de mayor a menor y menor a mayor --> lista.sort(reverse=True) // lista.sort()
    
'''
lista = []

while True:
    print("------------------------------")
    print("----------- MENÚ -------------")
    print("------------------------------")
    print("1. Crea una lista")
    print("2. Agrega elemento ")
    print("3. Borrar elemento")
    print("4. Borrar lista ")
    print("5. Ordena elementos")
    print("6. Mostrar lista")
    print("7. Salir")

    opcion = input ("Elige una de las 7 opciones: ")

    if opcion == "1":
        elementos = input("Introduce elementos separados por comas: ")
        lista = [e.strip() for e in elementos.split(",")]
        print("Lista creada:", lista)

    elif opcion == "2":
        elemento = input("Introduce el elemento: ")
        lista.append(elemento)
        print("Agregado correctamente.")

    elif opcion == "3":
        elemento = input("Introduce el elemento que quieres borrar: ")
        if elemento in lista:
            lista.remove(elemento)
            print("Se ha eliminado correctamente")
        else:
            print("Error!!!!... El elemento no ha sido encontrado")

    elif opcion == "4":
        lista.clear()
        print("La lista se ha borrado")

    elif opcion == "5":
        orden = input("¿Quieres ordenar de mayor a menor? S/N: ")
        try:
            lista.sort(reverse=(orden.lower() == "s"))
            print("Lista ordenada: ", lista)
        except TypeError:
            print("Error... No se puede ordenar una lista con distintos tipos de datos")

    elif opcion == "6":
        print("Lista actual: ", lista)

    elif opcion == "7":
        print("Cerrando programa...")
        break
    
    else:
        print("Opción NO valida.")