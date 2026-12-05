import csv
import os
from datetime import datetime
import requests
from dotenv import load_dotenv

def ver_historial_personal(usuario_actual):

    ciudad = input("Ingrese una ciudad: ").strip()

    if ciudad == "":
        print("Debe ingresar una ciudad.")
        return

    consultas = []

    try:

        with open(
            "historial_global.csv",
            "r",
            newline="",
            encoding="utf-8"
        ) as archivo:

            lector = csv.DictReader(archivo)

            for fila in lector:

                if (
                    fila["NombreDeUsuario"].lower() == usuario_actual.lower()
                    and
                    fila["Ciudad"].lower() == ciudad.lower()
                ):

                    consultas.append(fila)

    except FileNotFoundError:
        print("No existe historial_global.csv.")
        return

    if len(consultas) == 0:
        print(f"No hay consultas registradas para {ciudad}.")
        return

    consultas.sort(
        key=lambda fila: fila["Fecha/Hora completa"],
        reverse=True
    )

    print("\n=== HISTORIAL PERSONAL ===")

    for consulta in consultas:

        fecha_hora = consulta["Fecha/Hora completa"]

        fecha = fecha_hora[:10]
        hora = fecha_hora[11:]

        print(f"Fecha: {fecha}")
        print(f"Hora: {hora}")
        print(f"Temperatura: {consulta['Temperatura_C']} °C")
        print(f"Condición: {consulta['Condicion_Clima']}")
        print("-" * 30)

