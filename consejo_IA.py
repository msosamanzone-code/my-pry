import csv
# Importamos 'os' para leer las variables guardadas en el archivo .env
import os
# Importamos 'load_dotenv' para cargar el archivo .env al iniciar el programa
from dotenv import load_dotenv
# Importamos el cliente oficial 'genai' de la librería google-genai
from google import genai

load_dotenv() #carga las variables del archivo .env

def ultima_consulta(usuario_actual, archivo = "historial_global.csv"):
    ultima = None
    try:
        with open(archivo, "r", newline = "", encoding="utf-8") as f:
            lector = csv.DictReader(f)

            for fila in lector:
                if fila["NombreDeUsuario"].strip().lower() == usuario_actual.strip().lower():
                    ultima = fila
    except FileNotFoundError:
        return None

    return ultima

def obtener_consejo_ia(api_key, temperatura, condicion_clima, viento, humedad):
  """Devuelve un consejo de vestimenta usando una API de IA generativa."""
  try:
    cliente = genai.Client(api_key=api_key)
    prompt = (
      f"Sos un asistente de moda. Dame un consejo breve y practico de como vestirme hoy. "
      f"Clima: {temperatura}C, {condicion_clima}, viento {viento} km/h, humedad {humedad}%."
    )
    # Verifica el modelo gratuito vigente en la doc oficial (los nombres cambian).
    respuesta = cliente.models.generate_content(
      model="gemini-3.5-flash-lite", # confirma que siga siendo el flash gratuito vigente
      contents=prompt,
    )
    return respuesta.text
  except Exception as e:
    # No dejar que la app se rompa: informar y seguir.
    print(f"No se pudo generar el consejo con IA en este momento. Detalle: {e}")
    return "No se pudo generar un consejo con IA en este momento."

def menu_ia(usuario_actual):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Falta GEMINI_API_KEY en el archivo .env para usar el consejo IA.")
        return

    consulta = ultima_consulta(usuario_actual)
    if consulta is None:
        print("Aún no tienes consultas sobre el clima guardadas. Elija la opción 1 para avanzar.")
        return

    print(f"Generando tu consejo según tu última consulta en {consulta["Ciudad"]} ({consulta["Temperatura_C"]}°C, {consulta["Condicion_Clima"]})...")

    consejo = obtener_consejo_ia(api_key, consulta["Temperatura_C"], consulta["Condicion_Clima"], consulta["Viento_kmh"], consulta["Humedad_Porcentaje"])

    print("---CONSEJO DE VESTIMENTA---")
    print(consejo)
