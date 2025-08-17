class Cuenta:
    def __init__(self, nombre, monto):
        self.nombre = nombre
        self.monto = monto

    def mostrar_datos(self):
        print(f"Tituar: {self.nombre}")
        print(f"Monto: {self.monto}")

class CajaAhorro(Cuenta):
    def calcular_interes(self): 
        return 0 
    # No genera intereses
    
class PlazoFijo(Cuenta):
    def __init__(self, nombre, monto, plazo_dias, tasa_interes):
        super().__init__(nombre, monto)
        self.plazo_dias = plazo_dias
        self.tasa_intereses = tasa_interes

    def calcular_intereses(self):
        interes = self.monto * self.tasa_intereses * self.plazo_dias / 365
        return interes
    
    def mostrar_datos(self):
        super().mostrar_datos()
        print(f"Plazo (días): {self.plazo_dias}")
        print(f"Tasa de interés: {self.tasa_interes}")
