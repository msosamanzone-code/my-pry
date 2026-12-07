import csv
import shutil

def estadisticas_globales():
    print("Estadisticas Globales de Uso")
    total_consultas = 0
    suma_temperaturas = 0.0
    conteo_ciudades = {}  

    try:
        
        with open("historial_global.csv", "r", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)

            for fila in lector:
                total_consultas = total_consultas + 1
                
               
                temp = float(fila["Temperatura_C"])
                suma_temperaturas = suma_temperaturas + temp

               
                ciudad = fila["Ciudad"]
                if ciudad in conteo_ciudades:
                    conteo_ciudades[ciudad] = conteo_ciudades[ciudad] + 1
                else:
                    conteo_ciudades[ciudad] = 1

        
        if total_consultas == 0:
            print("Aun no hay consultas guardadas en el historial.")
            input("Presiona ENTER para volver al menu...")
            return

        
        promedio_temp = suma_temperaturas / total_consultas

      
        ciudad_mas_consultada = ""
        max_consultas = 0

        for ciudad, cantidad in conteo_ciudades.items():
            if cantidad > max_consultas:
                max_consultas = cantidad
                ciudad_mas_consultada = ciudad

        
        print("Numero total de consultas:", total_consultas)
        print("Temperatura promedio registrada:", round(promedio_temp, 2), "°C")
        print("Ciudad mas consultada:", ciudad_mas_consultada, "(", max_consultas, "consultas )")
        try:
            shutil.copyfile("historial_global.csv", "historial_completo.csv")
            print("Historial completo exportado a 'historial_completo.csv'.")
        except OSError as error:
            print(f"No se pudo exportar el historial: {error}")


    except FileNotFoundError:
        print("Todavia no existe el archivo 'historial_global.csv'.")
        print("Realiza primero una consulta de clima en la Opcion 1.")

    input("Presiona ENTER para volver al menu...")
