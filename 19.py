'''
Almacenar en una lista 5 empleados, cada elemento de la lista es una sublista con el nombre del empleado
junto a sus últimos tres sueldos (estos tres valores en una tupla). 
Basándonos en el ejercicio anterior, el programa debe tener las siguientes funciones:

       1)Carga de los nombres de empleados y sus últimos tres sueldos.
       2)Imprimir el monto total cobrado por cada empleado.
       3)Imprimir los nombres de empleados que tuvieron un ingreso trimestral mayor a 10000 en los últimos 3 meses.

Tener en cuenta que la estructura de datos si se carga por asignación debería ser similar a:
empleados = [["juan",(2000,3000,4233)] , ["ana",(3444,1000,5333)] ,  etc.   ]

'''
empleados = []

def cargar_empleados():
    for i in range(5):
        nombre = input("\nIngresa el nombre del empleado: ")
        sueldo1 = float(input("Ingresa el sueldo 1: "))
        sueldo2 = float(input("Ingresa el sueldo 2: "))
        sueldo3 = float(input("Ingresa el sueldo 3: "))
        empleados.append([nombre, (sueldo1, sueldo2, sueldo3)])

def imprimir_total():
    for empleado in empleados:
        nombre, sueldos = empleado
        total = sum(sueldos)
        print(f"·{nombre} cobró un total de {total:.2f} € en los ultimos 3 meses")

def imprimir_mayor():
    print("\nEmpleados con ingresos mayores a 10000 €: ")
    for empleado in empleados:
        nombre, sueldos = empleado
        if sum(sueldos) > 10000:
            print(nombre)

cargar_empleados()
imprimir_total()
imprimir_mayor()