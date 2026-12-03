import csv
import os
from datetime import datetime
import requests
from dotenv import load_dotenv

load_dotenv()

def obtener_clima_ciudad_owm(ciudad, api_key):
  base_url = "https://api.openweathermap.org/data/2.5/weather"
  parametros = {"q": ciudad, "appid": api_key, "units": "metric", "lang": "es"}
  try:
    respuesta = requests.get(base_url, params=parametros, timeout=10)
    respuesta.raise_for_status()
    return respuesta.json()
  except requests.exceptions.HTTPError as errh:
    if respuesta.status_code == 401:
      print("Error de autenticacion OWM: API Key invalida o aun no activada.")
    elif respuesta.status_code == 404:
      print(f"Error OWM: Ciudad '{ciudad}' no encontrada.")
    else:
      print(f"Error HTTP OWM: {errh}")
  except requests.exceptions.RequestException as err:
    print(f"Error de conexion/peticion OWM: {err}")
  return None

def guardar_en_historial(usuario, ciudad, fecha_hora, temperatura, condicion, humedad, viento_kmh):
    archivo = "historial_global.csv"
    encabezados = ["NombreDelUsuario",
                   "Ciudad",
                   "Fecha/Hora completa",
                   "Temperatura_C",
                   "Condicion_Clima",
                   "Humedad_Porcentaje",
                   "Viento_kmh"]

    #evaluamos si el archivo no existe o si está vacío (0 bytes)
    escribir_encabezado = not os.path.exists(archivo) or os.path.getsize(archivo) == 0

    with open(archivo, "a", newline = "") as f:
        escritor = csv.writer(f)
        if escribir_encabezado:
            escritor.writerow(encabezados)

        escritor.writerow([usuario, ciudad, fecha_hora, temperatura, condicion, humedad, viento_kmh])

def consultar_clima(usuario_actual):
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        print("Error: No se encontró la API")
        return

    ciudad = input("Ingrese el nombre de la ciudad: ").strip()

    if ciudad == "":
        print("Debe ingresar el nombre de una ciudad")
        return

    datos = obtener_clima_ciudad_owm(ciudad, api_key)
    print(datos)

    if datos is None:
        return

    nombre_ciudad = datos["name"]
    temperatura = round(datos["main"]["temp"], 1)
    sensacion_termica = round(datos["main"]["feels_like"], 1)
    humedad = datos["main"]["humidity"]
    condicion = datos["weather"][0]["description"]
    viento_ms = datos["wind"]["speed"]    
    #convierte el viento a m/s
    viento_kmh = round(viento_ms * 3.6, 1)

    # Obtiene la fecha y hora exacta de la computadora y la formatea como texto (Año-Mes-Día Hora:Minuto:Segundo)
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print(f"\n=== Clima actual en {nombre_ciudad} ===")
    print(f"Fecha y hora:      {fecha_hora}")
    print(f"Temperatura:       {temperatura}°C")
    print(f"Sensación térmica: {sensacion_termica}°C")
    print(f"Condición:         {condicion.capitalize()}")
    print(f"Humedad:           {humedad}%")
    print(f"Viento:            {viento_kmh} km/h")

    guardar_en_historial(
        usuario_actual,
        nombre_ciudad,
        fecha_hora,
        temperatura,
        condicion,
        humedad,
        viento_kmh
    )
    print("Consulta guardada exitosamente en historial_global.csv.")