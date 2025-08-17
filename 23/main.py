# main.py --> archivo de entrada a la Agenda

'''
Crear una clase que administre una agenda personal. Se debe almacenar el nombre, teléfono y mail
Debe mostrar un menú con las siguientes opciones:
    1.- Carga de un contacto en la agenda.
    2.- Listado completo de la agenda.
    3.- Consulta ingresando el nombre de la persona.
    4.- Modificación de su teléfono y mail.
    5.- Finalizar programa.
Debemos disponer de 2 archivos diferenciados: main y datos

'''

# IMPORTS ---------------------------------------------------------------------------------

from models.contacto import Contacto # Importamos la clase contacto desde la carpeta Models
from services.agenda import Agenda # Importa la agenda desde la carpeta Services
from utils.validaciones import validar_email, validar_nombre, validar_telefono

    # Importa la clase Contacto  que está definida en el módulo contacto.py, dentro del paquete (carpeta) Models
    # Abre la carpeta Models y coge el contacto, delc ual solamente vgamos acargar la clase Contacto


def mostrar_menu():
    print("---------------------------------------")
    print("--------- AGENDA DE CONTACTOS ---------")
    print("---------------------------------------")
    print("1. Agrega contacto")
    print("2. Listar contactos")
    print("3. Buscar contacto")
    print("4. Modificar contacto")
    print("5. Eliminar contacto")
    print("6. Salir")
    print("")


def main():
    agenda = Agenda()  # llamamos al método constructor de agendas

    while True:
        mostrar_menu()
        opcion = input("Selecciona la opción que desees (1-6): ").strip()

        if opcion == "1":
            while True:
                nombre = input("Introduce nombre: ").strip()
                if validar_nombre(nombre):
                    break
                print("El nombre no puede estar vacío...")

            while True:
                telefono = input("Introduce telefono: ").strip()
                if validar_telefono(telefono):
                    break
                print("Teléfono inválido... Introduce solo dígitos, mínimo 7 números")

            while True:
                email = input("Introduce email: ").strip()
                if validar_email(email):
                    break
                print("Formato de email incorrecto...")

            contacto = Contacto(nombre, telefono, email)
            agenda.agregar_contacto(contacto)

        elif opcion == "2":
            agenda.listar_contactos()

        elif opcion == "3":
            nombre = input("Introduce nombre a buscar: ").strip()
            agenda.buscar_contacto(nombre)

        elif opcion == "4":
            agenda.modificar_contacto()

        elif opcion == "5":
            nombre = input("Introduce nombre del contacto a eliminar: ").strip()
            agenda.eliminar_contacto(nombre)

        elif opcion == "6":
            print("Cerrando agenda...")
            break

        else:
            print("¡¡Error, opción inválida, inténtalo de nuevo\n\n")


if __name__ == "__main__":
    main()