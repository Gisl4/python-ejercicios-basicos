'''
· Un posible candidato a un empleo realizar un test de capacitación, se obtuvo la siguiente información:
    - cantidad total de preguntas que se le realizaron
    - cantidad de preguntas que contestó correctamente

· Se pide confeccionar un programa que:
    - ingrese los datos por teclado
    - informe el nivel del porcentaje de respuestas correctas que ha obtenido:
        - Nivel máximo: Porcentaje > = 90%
        - Nivel medio: Porcentaje > = 75% y < 90%
        - Nivel regular: Porcentaje > = 50 % y < 75%
        - Fuera de nivel: Porcentaje < 50%.
'''
total_preguntas = int(input("Ingresa la cantidad total de preguntas: "))
correctas = int(input("Ingresa la cantidad de respuestas correctas: "))

if total_preguntas <= 0:
    print("La cantidad total de preguntas tiene que ser mayor que cero.")
elif correctas < 0 or correctas > total_preguntas:
    print("La cantidad de respuestas NO es válida.")
else:
    
    porcentaje = (correctas / total_preguntas) * 100

    if porcentaje >= 90:
        nivel = "Nivel máximo"
    elif porcentaje >= 75:
        nivel = "Nivel medio"
    elif porcentaje >= 50:
        nivel = "Nivel regular"
    else:
        nivel = "Fuera de nivel"
        
    print(f"El porcentaje de respuestas correctas: {porcentaje:.2f}%")
    print(f"Nivel alcanzado: {nivel}")