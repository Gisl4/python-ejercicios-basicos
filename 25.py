'''
Crear un diccionario en Python que defina como clave el DNI/NIE de una persona y como valor un string
con su nombre. Desarrollar las siguientes funciones:
    1.- Cargar por teclado los datos de 4 personas.
    2.- Listado completo del diccionario.
    3.- Consulta del nombre de una persona ingresando su número de documento.
    
'''
personas = {}

def menu():
    while True:
        print("---------------------------------------")
        print("-------------- DNI/NIE ----------------")
        print("---------------------------------------")
        print("1. Ingresa DNI/NIE")
        print("2. Mostrar listado")
        print("3. Consultar persona")
        print("4. Salir")
        print("")

        opcion = input("Selecciona una de las 4 opciones: ")

        if opcion == "1":
            cargar()
        elif opcion == "2":
            mostrar()
        elif opcion == "3":
            consultar()
        elif opcion == "4":
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")

def cargar():
    for i in range(4):
        while True:
            dni = input(f"Ingresa el DNI/NIE de la persona {i+1}: ").strip()
            if dni in personas:
                print("Ya existe... Intenta ingresando otro.")
            else:
                break
        nombre = input(f"Ingresa el nombre de la persona {i+1}: ").strip()
        personas[dni] = nombre
    print("Cargado correctamente.")

def mostrar():
    print("Listado completo de personas: ")
    for dni, nombre in personas.items():
        print(f"DNI/NIE {dni} | Nombre: {nombre}")
    print("")

def consultar():
    dni = input("DNI/NIE a consultar: ").strip()
    if dni in personas:
        print(f"Persona asociada: {personas[dni]}")
    else:
        print("No existe una persona con ese DNI/NIE.")

menu()
