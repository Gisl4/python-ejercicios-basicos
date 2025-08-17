'''
HARDCORE: Tenemos que controlar que:
    - se introduzca una clave que no tenga ningún espacio en blanco
    - no contenga ninguna instrucción <script> o </script>
    - que esté entre 10 y 20 caracteres.
Implementar un código que repita la petición tantas veces como no se cumplan los aspectos que pedimos.
A utilizar, cualquier código, cualquier instrucción....

'''

clave = []
def programa():
    while True:
        print("------------------------------")
        print("---- Validación de claves ----")
        print("------------------------------")
        print("1. Ingresar contraseña")
        print("2. Salir")
        print("")
        
        
        opcion = input("Selecciona una de las 2 opciones: ")
        
        if opcion == "1":
            ingresa_contrasenia()
        elif opcion == "2":
            print("Cerrando programa...")
            break
        else:
            print("Opción NO valida.")
        
def ingresa_contrasenia():
    while True:
        clave = input("Escribe la contraseña: ")

        # Validaciones
        if " " in clave:
            print("Error!!!... La clave no puede contener espacios en blanco")
        elif "<script>" in clave.lower() or "</script" in clave.lower():
            print("Error!!!... La clave no puede contener etiquetas <script>")
        elif len(clave) < 10 or len(clave) > 20:
            print("Error!!!!... la clave debe contener de 10 a 20 caracteres")
        else:
            print("La clave se guardo correctamente\n")
            break
         
        
if __name__ == "__main__":
    programa()
    
programa()