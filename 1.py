'''
Crear un programa con la siguiente información

- Las edades de 5 estudiantes del turno tarde.
- Las edades de 6 estudiantes del turno tarde.
- Las edades de 11 estudiantes del turno noche .
- Las edades de cada estudiante deben ingresarse por teclado.

¿Qué tenemos que hacer?
    a) Obtener el promedio de las edades de cada turno (tres promedios)
    b) Imprimir dichos promedios (promedio de cada turno)
    c) Mostrar por pantalla un mensaje que indique cual de los tres turno tiene un promedio de edades mayor.
'''
alumnos = []

def instituto():
    while True:
        print("--------------------------------------------")
        print("----------- Registro de Alumnos ------------")
        print("--------------------------------------------")
        print("1. Registrar alumno")
        print("2. Editar alumno")
        print("3. Borrar alumno")
        print("4. Ver historial de alumnos")
        print("5. Ver promedios por turno y comparativa")
        print("6. Salir")
        print()
        
        opcion = input("Selecciona una de las opciones: ")
        print()
        
        if opcion == "1":
            registrar_alumno()
        elif opcion == "2":
            editar_alumno()
        elif opcion == "3":
            borrar_alumno()
        elif opcion == "4":
            ver_historial()
        elif opcion == "5":
            calcular_promedios_y_mostrar()
        elif opcion == "6":
            print("Cerrando programa...")
            break
        else:
            print("Opción NO valida.")
            

def registrar_alumno():
    global alumnos
    nombre = input("Introduce Nombre del alumno: ")
    
    if len(alumnos) >= 22:
        print("Ya hay 22 alumnos registrados.")
        return
    
    try:
        edad = int(input("Edad: "))
    except ValueError:
        print("Edad inválida.")
        return
    
    turno = input(("turno: (mañana, tarde, noche): ")).lower()
    if turno not in ["mañana", "tarde", "noche"]:
        print("Ese turno NO es valido")
        return
    
    alumnos.append({"nombre": nombre, "edad": edad, "turno": turno})
    print("Alumno registrado.")

def editar_alumno():
    nombre = input("Introduce Nombre del alumno: ")
    
    for alumno in alumnos:
        if alumno ["nombre"] == nombre:
            alumno ["edad"] = int(input("Nueva edad: "))
            alumno ["turno"] = input("Nuevo Turno(mañana, tarde, noche): ")
            print("Se ha editado el Alumno.")
            return
        print("Alumno No encontrado")
    
def borrar_alumno():
    nombre = input("Nombre del alumno a borrar: ")
    for alumno in alumnos:
        if alumno["nombre"] == nombre:
            alumnos.remove(alumno)
            print("Alumno eliminado...")
            return
    print("Alumno NO encontrado.")

def ver_historial():
    if not alumnos:
        print("Historial vacio.")
        return
    for alumno in alumnos:
        print(f"Nombre: {alumno['nombre']}, Edad: {alumno['edad']}, Turno: {alumno['turno']}")
 
def calcular_promedios_y_mostrar():
    global alumnos
    
    turnos = {"mañana": [], "tarde": [], "noche": []}

    for alumno in alumnos:
        turno = alumno["turno"]
        edad = alumno["edad"]
        turnos[turno].append(edad)

    promedios = {}
    for turno, edades in turnos.items():
        if edades:
            promedio = sum(edades) / len(edades)
            print(f"Promedio de edad del turno {turno}: {promedio:.2f}")
            promedios[turno] = promedio
        else:
            print(f"No hay alumnos en el turno {turno}")
            promedios[turno] = 0

    mayor_turno = max(promedios, key=promedios.get)  # Comparativa de los promedios

    print(f"\n El turno **{mayor_turno.upper()}** tiene el promedio de EDADES más alto.")
     
if __name__ == "__main__":
    instituto()

instituto()