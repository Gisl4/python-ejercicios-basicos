'''
Crear y cargar una lista con 5 enteros por teclado.
Implementar un algoritmo que identifique el menor valor de la lista y la posición donde se encuentra.

'''

lista_numero = []

def menu():
    while True:
        print("--------------------------------")
        print("------- Crear y Cargar ---------")
        print("--------------------------------")
        print("1. Cargar lista")
        print("2. Mostrar lista")
        print("3. Mostrar menor y su posición")
        print("4. Salir")
        print("")
        
        opcion = input("Selecciona una de las opciones: ")
        print()
        
        if opcion == "1":
            cargar_lista()
        elif opcion == "2":
            mostrar_lista()
        elif opcion == "3":
            mostrar_menor_posicion()
        elif opcion == "4":
            print("Cerrando programa...")
            break
        else:
            print("Opción NO válida.")


def cargar_lista():
    global lista_numero
    lista_numero = []
    for i in range(5):
        while True:
            try:
                num = int(input(f"Ingresá el número {i + 1}: "))
                lista_numero.append(num)
                break
            except ValueError:
                print("Eso no es un número válido. Probá de nuevo.")



def mostrar_lista():
    if not lista_numero:
        print("La lista está vacía. Primero cargala.")
    else:
        print("Lista actual:", lista_numero)



def mostrar_menor_posicion():
    if not lista_numero:
        print("La lista está vacía. Primero cargala.")
    else:
        menor = lista_numero[0]
        posicion = 0
        for i in range(1, len(lista_numero)):
            if lista_numero[i] < menor:
                menor = lista_numero[i]
                posicion = i
        print(f"El menor valor es {menor} y está en la posición {posicion} (índice desde 0).")    



if __name__ == "__main__":
    menu()

menu()