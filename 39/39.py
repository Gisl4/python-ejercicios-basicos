'''
HARDCORE!! Conversor de monedas con tasas en tiempo real:
Escribe un programa que convierta una cantidad de una moneda a otra utilizando tasas obtenidas desde una API (puedes simular la respuesta de la API si no deseas usar una real).
Puedes utilizar las siguientes APIS:
●	https://www.frankfurter.app/
●	https://currencyapi.com/

'''
import requests
import os
import json
import csv
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("API_KEY")
BASE_URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}"
MONEDAS_FILE = "monedas.json"
HISTORIA_FILE = "historial.json"

def obtener_tasas(base="EUR"):
    url = f"{BASE_URL}/latest/{base}"
    try:
        resp = requests.get(url)
        resp.raise_for_status()
        data = resp.json()
        return {
            "fecha": data["time_last_update_utc"],
            "tasas": data["conversion_rates"]
        }
    except Exception as e:
        print("Error al obtener las tasas:", e)
        return None

def obtener_codigos_monedas():
    url = f"{BASE_URL}/codes"
    try:
        resp = requests.get(url)
        resp.raise_for_status()
        data = resp.json()
        return [code for code, _ in data["supported_codes"]]
    except Exception as e:
        print("Error al obtener los códigos de moneda:", e)
        return []

def cargar_monedas():
    if os.path.exists(MONEDAS_FILE):
        with open(MONEDAS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def guardar_monedas(monedas):
    with open(MONEDAS_FILE, "w", encoding="utf-8") as f:
        json.dump(monedas, f, indent=2, ensure_ascii=False)

def guardar_en_historial(origen, destino, cantidad, resultado, fecha):
    conversion = {
        "fecha": fecha,
        "origen": origen,
        "destino": destino,
        "cantidad": cantidad,
        "resultado": resultado
    }
    historial = []
    if os.path.exists(HISTORIA_FILE):
        with open(HISTORIA_FILE, "r", encoding="utf-8") as f:
            historial = json.load(f)
    historial.append(conversion)
    with open(HISTORIA_FILE, "w", encoding="utf-8") as f:
        json.dump(historial, f, indent=2, ensure_ascii=False)

def ver_historial():
    if not os.path.exists(HISTORIA_FILE):
        print("No hay historial de conversiones.")
        return
    with open(HISTORIA_FILE, "r", encoding="utf-8") as f:
        historial = json.load(f)
    if not historial:
        print("El historial está vacío.")
        return
    print("\n--- Historial de conversiones ---")
    for i, c in enumerate(historial, 1):
        print(f"{i}. [{c['fecha']}] {c['cantidad']:.2f} {c['origen']} → {c['resultado']:.2f} {c['destino']}")

def exportar_historial_csv():
    if not os.path.exists(HISTORIA_FILE):
        print("No existe historial para exportar.")
        return
    with open(HISTORIA_FILE, "r", encoding="utf-8") as f:
        historial = json.load(f)
    if not historial:
        print("Historia vacía, no hay que exportar.")
        return
    nombre_archivo = "historial_conversiones.csv"
    with open(nombre_archivo, "w", newline='', encoding="utf-8") as csvfile:
        campos = ["Fecha", "Moneda Origen", "Moneda Destino", "Cantidad", "Resultado"]
        escritor = csv.DictWriter(csvfile, fieldnames=campos)
        escritor.writeheader()
        for c in historial:
            escritor.writerow({
                "Fecha": c["fecha"],
                "Moneda Origen": c["origen"],
                "Moneda Destino": c["destino"],
                "Cantidad": f"{c['cantidad']:.2f}",
                "Resultado": f"{c['resultado']:.2f}"
            })
    print(f"El historial ha sido exportado con éxito a '{nombre_archivo}'")

def conversor_moneda(monedas_existentes):
    print("·····························")
    print("\n··· Conversor de Moneda ···")
    print("·····························")
    origen = input("Moneda de origen (Ejemplo: EUR): ").upper()
    destino = input("Moneda de destino (Ejemplo: MXN): ").upper()
    try:
        cantidad = float(input("Cantidad a convertir: "))
    except ValueError:
        print("Cantidad no válida.")
        return
    monedas_api = obtener_codigos_monedas()
    if origen not in monedas_api or destino not in monedas_api:
        print("Una o ambas monedas no son válidas según la API.")
        return
    datos = obtener_tasas(origen)
    if not datos:
        print("No se han obtenido las tasas de cambio.")
        return
    tasas = datos["tasas"]
    fecha = datos["fecha"]
    tasa_destino = tasas.get(destino)
    if tasa_destino is None:
        print(f"No disponibles tasas para {destino}.")
        return
    resultado = cantidad * tasa_destino
    nombre_origen = monedas_existentes.get(origen, origen)
    nombre_destino = monedas_existentes.get(destino, destino)
    print(f"\nTasa actualizada: {fecha}")
    print(f"{cantidad:.2f} {origen} ({nombre_origen}) = {resultado:.2f} {destino} ({nombre_destino})")
    guardar_en_historial(origen, destino, cantidad, resultado, fecha)


def menu():
    monedas = cargar_monedas()
    while True:
        print("\n-----------------------------------")
        print("------- Conversor de Moneda -------")
        print("-----------------------------------")
        print("1. Agregar/editar nombre de moneda")
        print("2. Ver nombres de monedas personalizadas")
        print("3. Ver historial de conversiones")
        print("4. Exportar historial a CSV")
        print("5. Conversor de moneda")
        print("6. Salir")
        opcion = input("Elige una opción (1‑6): ")
        if opcion == "1":
            codigo = input("Código de moneda (Ej: EUR): ").upper()
            nombre = input(f"Nombre personalizado para {codigo}: ")
            monedas[codigo] = nombre
            guardar_monedas(monedas)
            print(f"Guardado: {codigo} = {nombre}")
        elif opcion == "2":
            if not monedas:
                print("No hay monedas personalizadas.")
            else:
                print("Monedas personalizadas:")
                for c, n in monedas.items():
                    print(f"{c}: {n}")
        elif opcion == "3":
            ver_historial()
        elif opcion == "4":
            exportar_historial_csv()
        elif opcion == "5":
            conversor_moneda(monedas)
        elif opcion == "6":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    menu()
