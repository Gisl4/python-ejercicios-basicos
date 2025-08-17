'''
Escribe una función que reciba una fecha en formato "dd/mm/aaaa" y la convierta a "aaaa-mm-dd", y viceversa.
'''
def convertir_fecha(fecha):
    if "/" in fecha:
        partes = fecha.split("/")
        if len(partes) == 3:
            dia, mes, anio = partes
            return f"{anio}-{mes.zfill(2)}-{dia.zfill(2)}"  # formato "aaaa-mm-dd"
    elif "-" in fecha:
        partes = fecha.split("-")
        if len(partes) == 3:
            anio, mes, dia = partes
            return f"{dia.zfill(2)}/{mes.zfill(2)}/{anio}"  # formato "dd/mm/aaaa"
    return "Error, formato no reconocido."


print(convertir_fecha("30/07/2025"))  
print(convertir_fecha("2025-07-30"))  