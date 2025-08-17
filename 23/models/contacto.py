# contacto.py  --> Define las clases y métodos que vamos a utilizar en la agenda

# CLASS -----------------------------------------------
class Contacto:
    def __init__(self, nombre: str, telefono: str, email: str = ""):
        self.nombre = nombre.strip()
        self.telefono = telefono.strip()
        self.email = email.strip()

    def __str__(self):
        return f"{self.nombre} | Tlf: {self.telefono} | Email: {self.email or 'N/A'}"

    def actualizar(self, telefono: str, email: str):
        self.telefono = telefono.strip()
        self.email = email.strip()