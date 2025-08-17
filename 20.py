'''
Confeccionar una clase que permita carga el nombre y la edad de una persona.
Mostrar los datos cargados.
Imprimir un mensaje si es mayor de edad (edad>=18)

Sintaxis para generar una clase:
class nommbreClase:
    declaración_atributo --> las características de cada objeto de esta clase
    declaración_constructor --> inicializar el objeto de la clase, lo que llamamos instanciar
    declaración_método/s --> las acciones que pueden hacer los objetos (funciones)
    
'''

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def datos(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")

    def mayor_edad(self):
        if self.edad >= 18:
            print(f"·{self.nombre} es mayor de edad.")
        else:
            print(f"·{self.nombre} no es mayor de edad.")

persona1 = Persona("Luis", 16)
persona1.datos()
persona1.mayor_edad()

persona2 = Persona("Thom", 67)
persona2.datos()
persona2.mayor_edad()