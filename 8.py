'''
Crear y cargar en un lista los nombres de 5 países y en otra lista paralela la cantidad de habitantes del mismo.
Ordenar alfabéticamente e imprimir los resultados.
Por último ordenar con respecto a la cantidad de habitantes (de mayor a menor) e imprimir nuevamente.

'''

paises = ["España", "Francia", "Alemania", "México", "Italia"]
habitantes = [34546, 236745, 676864, 8234545, 937837]
print(paises, habitantes)

paises_habitantes = [(paises[i], habitantes[i]) for i in range (len(paises))]

paises_habitantes.sort(key=lambda x: x[0])
print("\nOdenado alfabeticamente: ")
for pais, hab in paises_habitantes:
    print(f"·{pais}: {hab} habitantes")

paises_habitantes.sort(key=lambda x: x[1], reverse=True)
print("\nOrdenado por cantiades de habitantes de mayor a menor: ")
for pais, hab in paises_habitantes:
    print(f"·{pais}: {hab} habitantes")

