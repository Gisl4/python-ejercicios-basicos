'''
Realizar las siguientes nuevas acciones en nuestro CRUD:
    	1. Recuperar el valor del campo auto_increment en un insert
   		2. Inserción de múltiples filas en una tabla
    	3. Área para creación de una base de datos y tablas nuevas
    	4. Área para borrar una base de datos
    	5. Borrar una tabla y crear otra con el mismo nombre

	
auto_increment --> simula una base de datos, guardando el numero del ID disponible para la tabla.
'''
# variables globales, declarando un diccionario vacío que actua como BD en memoria
base_de_datos = {}

# función principal
def acciones():
	while True:
		print("----------------------------------------")
		print("-------------Acciones-------------------")
		print("----------------------------------------")
		print("1. Recuperar valor")
		print("2. Inserción de múltiples filas en la tabla")
		print("3. Creación de una BD y tablas nuevas")
		print("4. Borrar base de datos")
		print("5. Borrar tabla y crear nueva con el mismo nombre")
		print("6. Salir")
		print("")

		opcion = input("Introduce un número del 1 al 6: ")

		if opcion == "1":
			recuperar_valor()
		elif opcion == "2":
			insercion_mult_tablas()
		elif opcion == "3":
			creacion_bd()
		elif opcion == "4":
			borrar_bd()
		elif opcion == "5":
			borrar_tabla_crear_nueva()
		elif opcion == "6":
			print("Cerrando programa...")
			break
		else:
			print("La opción NO es valida.")


def recuperar_valor():
	nombre_tabla = input("Nombre de la tabla a insertar: ")
	if nombre_tabla in base_de_datos:
		nombre = input("Ingresa un nombre: ")
		id_actual = base_de_datos[nombre_tabla]['__auto_increment__']
		base_de_datos[nombre_tabla]['datos'].append({"id": id_actual, "nombre": nombre})
		print(f"ID insertado: {id_actual}")
		base_de_datos[nombre_tabla]['__auto_increment__'] += 1
	else:
		print("No existe la tabla.")

def insercion_mult_tablas():
	nombre_tabla = input("Nombre de la tabla en la cual se van a insertar multiples registros: ")
	if nombre_tabla in base_de_datos:
		try:
			cantidad = int(input("Cantidad de registros a insertar: "))
		except ValueError:
			print("Se debe de ingresar un número")
			return
		
		for _ in range(cantidad):
			nommbre = input("Nombre: ")
			id_actual = base_de_datos[nombre_tabla]['__auto_increment__']
			base_de_datos[nombre_tabla]['datos'].append({"id": id_actual, "nombre": nommbre})
			print(f"Insetado: ID={id_actual}, Nombre={nommbre}")
			base_de_datos[nombre_tabla]['__auto_increment__'] += 1
	else:
		print("No existe la tabla")

def creacion_bd():
	nombre_tabla = input("Nombre de la nueva tabla: ")
	if nombre_tabla in base_de_datos:
		print("La tabla existe")
	else:
		base_de_datos[nombre_tabla] = {
			"__auto_increment__": 1,
			"datos": []
		}
		print(f"Tabla '{nombre_tabla}' creada correctamente.")

def borrar_bd():
	confirmacion = input("¿Quieres borrar TODAS las tablas? (S/N): ")
	if confirmacion.upper() == 'S':
		base_de_datos.clear()
		print("Se han borrado todas las tablas.")
	else:
		print("No se ha podido borrar las tablas.")

def borrar_tabla_crear_nueva():
	nombre_tabla = input("Ingresa el nombre de la tabla a recrear: ")
	base_de_datos[nombre_tabla] = {
		"__auto_increment__": 1,
		"datos": []
	}
	print(f"Tabla '{nombre_tabla}' se ha recreado la tabla (borrada y creada nuevamente).")


acciones()