'''
En un curso de 4 alumnos se registraron las notas de sus exámenes y se deben procesar de acuerdo a lo siguiente:
    a) Ingresar nombre y nota de cada alumno (almacenar los datos en dos listas paralelas)
    b) Realizar un listado que muestre los nombres, notas y condición del alumno.
    En la condición colocar:
        · "Muy Bueno" si la nota es mayor o igual a 8
        · "Bueno" si la nota está entre 4 y 7
        · "Insuficiente" si la nota es inferior a 4
    c) Imprimir cuantos alumnos tienen la leyenda “Muy Bueno”.
    
'''

alumnos = []
notas = []
muy_bueno_count = 0

for i in range(4):
    alumno = input(f"\n·Ingresa el nombre del alumno {i+1}: ")
    while True:
        try:
            nota = float(input(f"·Ingresa la nota de {alumno} del  0 al 10: "))
            if 0 <= nota <= 10:
                break
            else:
                print("Error, la nota debe ser entre 0 y 10.")
        except ValueError:
            print("Ingresa una nota valida.")
    alumnos.append(alumno)
    notas.append(nota)

for i in range(4):
    condicion = ""
    if notas[i] >= 8:
        condicion = "Muy Bueno"
        muy_bueno_count += 1
    elif 4 <= notas[i] < 8:
        condicion = "Bueno"
    else:
        condicion = "Insuficiente"
    print(f"\n·{alumnos[i]} | Nota: {notas[i]} | Condicióm: {condicion}\n")
print(f"La cantidad de alumnos con 'Muy Bueno': {muy_bueno_count}\n")