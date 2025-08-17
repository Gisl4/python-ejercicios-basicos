# agenda.py  -->  Define la lógica de la agenda

##### remove -> para listas
##### delete -> borrar todo

# CLASS -----------------------------------------------
# agenda.py
class Agenda:
    def __init__(self):
        self.contactos = []

    def agregar_contacto(self, contacto):
        self.contactos.append(contacto)
        print(f"Contacto '{contacto.nombre}' agregado")

    def eliminar_contacto(self, nombre):
        for i, contact in enumerate(self.contactos):
            if contact.nombre.lower() == nombre.lower():
                del self.contactos[i]
                print(f"Contacto '{nombre}' borrado de la agenda")
                return
        print("Contacto no encontrado")

    def buscar_contacto(self, nombre):
        encontrados = [c for c in self.contactos if nombre.lower() in c.nombre.lower()]
        if encontrados:
            print("Contactos encontrados:")
            for c in encontrados:
                print(f"- {c}")
        else:
            print(f"No existen contactos con el nombre {nombre}.")

    def listar_contactos(self):
        if not self.contactos:
            print("La agenda está vacía.")
        else:
            print("\n-- Lista de Contactos --")
            for c in self.contactos:
                print(f"- {c}")

    def modificar_contacto(self):
        nombre = input("Introduce nombre del contacto a modificar: ").strip()
        for contact in self.contactos:
            if contact.nombre.lower() == nombre.lower():
                nuevo_telefono = input("Nuevo teléfono: ").strip()
                nuevo_email = input("Nuevo email: ").strip()
                contact.actualizar(nuevo_telefono, nuevo_email)
                print(f"Contacto '{nombre}' modificado correctamente.")
                return
        print(f"No se encontró contacto con nombre '{nombre}'.")

