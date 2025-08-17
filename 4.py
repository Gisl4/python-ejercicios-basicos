'''
· En una empresa trabajan 'N' empleados cuyos sueldos oscilan entre Є100 y Є500, realizar un programa que:
    - lea los sueldos que cobra cada empleado
    - informe cuántos empleados cobran entre Є100 y Є300
    - ademàs el programa deberá informar el importe que gasta la empresa en sueldos al personal
'''

def empresa():
    sueldos = []
    while True:
        print("\n------------------------------")
        print("---------- EMPLEADOS -----------")
        print("--------------------------------")
        print("1. Ingresar sueldo de un empleado")
        print("2. Mostrar cuántos empleados cobran entre €100 y €300")
        print("3. Mostrar el gasto total en sueldos")
        print("4. Mostrar todos los sueldos registrados")
        print("5. Salir")
        print("")
        
        opcion = input("Selecciona una de las 5 opciones: ")
        
        if opcion == "1":
            ingresar_sueldo(sueldos)
        elif opcion == "2":
            mostrar_empleados_cobran(sueldos)
        elif opcion == "3":
            mostrar_gasto_total(sueldos)
        elif opcion == "4":
            mostrar_todos_los_sueldos(sueldos)
        elif opcion == "5":
            print("👋 Programa Cerrado... Vuelve Pronto!!!")
            break
        else:
            print("⚠️  Opcion NO valida... ⚠️")
        

def ingresar_sueldo(sueldos):
    try:
        sueldo = float(input(" 🔸 Ingresa sueldo de empleado que sea entre €100 - €500: "))
        if 100 <= sueldo <= 500:
            sueldos.append(sueldo)
            print("El suedo se ha ingresado correctamente...")
        else:
            print(" 🔸 El saldo se encuentra fuera del rango permitido...")
    except ValueError:
        print("Operación invalida, ingrese un número")
    return sueldos


def mostrar_empleados_cobran(sueldos):
    empleados_rango = [suel for suel in sueldos if 100 <= suel <= 300]
    print(f" 🔸 Los empleados que cobran entre €100 y €300: {len(empleados_rango)}")


def mostrar_gasto_total(sueldos):
    total = sum(sueldos)
    print(f" 🔸 El gasto total en sueldo es: €{total}")


def mostrar_todos_los_sueldos(sueldos):
    if not sueldos:
        print("No existe registro de sueldos")
    else:
        print("🔸 Los sueldos registrados: ")
        for i, sueldo in enumerate(sueldos, start=1):
            print(f"{i}.€{sueldo}")
    
        
if __name__ == "__main__":
    empresa()
    
empresa()