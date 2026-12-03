# ==========================
# CONSEJOS IA SIMULADOS
# ==========================
import csv
import os
from datetime import datetime
import requests
from dotenv import load_dotenv
def consejo_ia(temp, clima, viento, humedad):

    clima = clima.lower()

    if temp <= 5:
        return "Hace mucho frío. Usa abrigo grueso, bufanda y guantes."

    elif temp <= 15:
        return "Temperatura fresca. Se recomienda una campera."

    elif temp <= 25:

        if "lluvia" in clima:
            return "Lleva paraguas y una campera impermeable."

        return "Clima agradable. Ropa cómoda y ligera."

    elif temp <= 35:

        if humedad > 70:
            return "Hace calor y hay mucha humedad. Usa ropa liviana y mantente hidratado."

        return "Hace calor. Usa ropa fresca, gorra y protector solar."

    else:
        return "Temperatura extrema. Evita la exposición prolongada al sol y toma mucha agua."
