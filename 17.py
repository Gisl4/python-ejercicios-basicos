'''
Almacenar los nombres de 5 productos y sus precios. Utilizar una lista y cada elemento una tupla con el nombre y el precio.
Desarrollar las funciones:
        1) Cargar por teclado.
        2) Listar los productos y precios.
        3) Imprimir los productos con precios comprendidos entre 10 y 15.
        
'''

# 1) Cargar por teclado.
def productos_por_carga():
    productos = []
    for i in range(5):
        nombre = input(f"Ingrese el nombre del producto {i+1}: ")
        precio = float(input(f"Ingrese el precio de {nombre}: "))
        productos.append((nombre, precio))
    return productos
# 2 Listar los productos y precios.
def productos_por_lista(productos):
    print("Lista de productos: ")
    for nombre, precio in productos:
        print(f"{nombre}: ${precio}")
# 3 3) Imprimir los productos con precios comprendidos entre 10 y 15.
def imprimir_prodcuto(productos):
    print("Productos con precios entre 10 y 15: ")
    for nombre, precio in productos:
        if 10 <= precio <= 15:
            print(f"{nombre}: ${precio}")

productos = productos_por_carga()
productos_por_lista(productos)
imprimir_prodcuto(productos)

