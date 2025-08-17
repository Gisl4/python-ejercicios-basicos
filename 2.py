'''
· Crear un programa en el que pida una oración por teclado, la cual pueda tener letras tanto en mayúsculas como minúsculas.
· Contar la cantidad de vocales.
· Crear un segundo string con toda la oración en minúsculas para que sea más fácil disponer la condición que verifica que es una vocal.

EXPLICACIÓN:
Para saber qué tipo de variable está trabajando el código, se utiliza type(variable)

frase.lower() --> convierte la frase a minúsculas
frase.upper() --> convierte la frase a mayúsculas

'''
oracion_usuario = ""
inicio = True

def programa ():
    while inicio:
        global oracion_usuario
        print("------ Contador de palabras -------")
        print("")
        print("1. Escribe una oración: ")
        print("2. Ver oración actual: ")
        print("3. Conteo de vocales de la oración: ")
        print("4. Conteo de palabras de la oración:")
        print("5. Salir del programa")
        print("")
        
        opcion = input("Selecciona una de las 5 opciones: ").strip()
        print("")
        
        if opcion == "1":
            escribir_oracion()
        elif opcion == "2":
            ver_oracion()
        elif opcion == "3":
            conteo_vocales()
        elif opcion == "4":
            conteo_palabras()
        elif opcion == "5":
            print("Programa Cerrado... Vuelve Pronto!!!")
            break
        else:
            print("⚠️  Opcion NO valida... ⚠️")


def escribir_oracion():
    global oracion_usuario
    oracion_usuario = input("🖊️  Escribe una oración: ")
    print("")


def ver_oracion():
    if oracion_usuario:
        print(f" 📃  Tú oración es: '{oracion_usuario}'\n")
    else:
        print("😰 No has escrito una oración...\n")


def conteo_vocales():
    if oracion_usuario:
        cantidad = contando_vocales(oracion_usuario)
        print(f" 📃  Esta oración contiene {cantidad} de vocales\n")
    else:
        print("😰 Tienes que escribir una oración...\n")


def conteo_palabras():
    if oracion_usuario:
        cantidad = contando_palabras(oracion_usuario)
        print(f" 📃  Esta oración contiene {cantidad} de palabras\n")
    else:
        print("😰 Tienes que escribir una oración...\n")


def contando_vocales(oracion):
    oracion = oracion.lower()
    vocales = 'aeiou'
    return sum (1 for letra in oracion if letra in vocales)


def contando_palabras(oracion):
    palabras = oracion.strip().split()
    return len(palabras)
        
    
if __name__ == "__main__":
    programa()

programa()