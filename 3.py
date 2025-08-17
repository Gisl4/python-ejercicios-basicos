'''
· Solicitar por teclado el ingreso de una clave por teclado y almacenarla en una cadena de caracteres.
· Controlar que el string ingresado tenga entre 10 y 20 caracteres para que sea válido, en caso contrario mostrar un mensaje de error.
'''
clave = []
def programa():
    while True:
        print("------------------------------")
        print("---- Validación de claves ----")
        print("------------------------------")
        print("1. Ingresa una contraseña: ")
        print("2. Saliendo del programa...")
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
    clave = input("Escribe la contraseña: ")
    if len(clave) < 10 or len(clave) > 20:
        print("")
        print("Clave invalida...")
        print("")
    else:
        print("Clave correctamente guardada.")
    return
         
        
if __name__ == "__main__":
    programa()
    
programa()