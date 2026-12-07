import csv
import clima_actual
import ver_historial_personal
import Estadisticas_globales_e_historial as estadisticas_globales_e_historial
import consejo_IA
import acerca_de


def controlar_contraseña(clave):
    errores = [] #lista que guarda los errores acumulados

    #contraseña segura 12 carácteres, símbolos, números y letras
    if len(clave) < 12:
        errores.append("Tener al menos 12 carácteres")

    mayuscula = False
    minuscula = False
    numero = False
    simbolo = False
    mayusculas = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
    minusculas = "abcdefghijklmnñopqrstuvwxyz"
    numeros = "0123456789"
    simbolos = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"

    for letra in clave:
        if letra in mayusculas:
            mayuscula = True
            
        if letra in minusculas:
            minuscula = True

        if letra in numeros:
            numero = True

        if letra in simbolos:
            simbolo = True

    if not mayuscula:
        errores.append("Incluir al menos una mayúscula")

    if not minuscula:
        errores.append("Incluir al menos una minúscula")

    if not numero:
        errores.append("Incluir al menos un número")

    if not simbolo:
        errores.append("Incluir al menos un símbolo")

    return errores

def registrar_usuario():
    while True:
        nuevo_usuario = input("Elija un nombre de usuario: ")
        repetido = False

        try:
            with open("usuarios_simulados.csv", "r", newline="", encoding="utf-8") as f:
                lector = csv.DictReader(f)
                for fila in lector:
                    if fila.get("username") == nuevo_usuario:
                        repetido = True
        except FileNotFoundError:
            pass

        if nuevo_usuario == "":
            print("Debe escribir un nombre de usuario.")
        elif repetido:
            print("Este usuario ya está registrado, elija otro nombre.")
        else:
            break #sale del bucle

    while True:
        nueva_clave = input("Cree una contraseña de al menos 12 caracteres con números, mayúsculas, minúsculas y símbolos: ")
        lista_errores = controlar_contraseña(nueva_clave)

        if len(lista_errores) == 0:
            #Abrimos el csv en modo agregar (a = append) para agregar la contraseña
            with open("usuarios_simulados.csv", "a", newline="", encoding="utf-8") as f:
                escritor = csv.writer(f)
                escritor.writerow([nuevo_usuario, nueva_clave])

            print(f"¡Bienvenido {nuevo_usuario}!¡Por primera vez!")

            return nuevo_usuario
        else:
            print("Tu contraseña es débil. Te falta:")

            for error in lista_errores:
                print("- " + error)

            print("Aquí tiene un ejemplo de contraseña segura: Clima_2376@%Lluvia.")

def iniciar_sesion():
    usuario = input("Usuario: ").strip()
    clave = input("Contraseña: ").strip()

    try:
        with open("usuarios_simulados.csv", "r", newline="", encoding="utf-8") as f:
            lector = csv.DictReader(f)

            for fila in lector:
                if fila.get("username") == usuario and fila.get("password_simulada") == clave:
                    print(f"¡Bienvenido {usuario}!")
                    return usuario
    except FileNotFoundError:
        print("Aún no hay usuarios registrados. Por favor, regístrese primero (Opción 2).")
        return None

    print("Usuario o contraseña incorrectos.")
    return None

def menu_principal(usuario_actual):
    while True:
        print("\n=== MENÚ PRINCIPAL (Usuario: " + usuario_actual + ") ===")
        print("1. Consultar clima actual")
        print("2. Mi historial personal de consultas por ciudad")
        print("3. Mis estadísticas globales de uso. Exportar historial completo")
        print("4. Consejo IA - ¿Cómo me visto hoy?")
        print("5. Acerca de...")
        print("6. Cerrar sesión")

        opcion = input("Elije una opción (1 a 6): ").strip()

        if opcion == "1":
            clima_actual.consultar_clima(usuario_actual)
        elif opcion == "2":
            ver_historial_personal.ver_historial_personal(usuario_actual)  
        elif opcion == "3":
            estadisticas_globales_e_historial.estadisticas_globales()
        elif opcion == "4":
            consejo_IA.menu_ia(usuario_actual)
        elif opcion == "5":
            acerca_de.acerca_de()
        elif opcion == "6":
            print("Cerrando sesión...")
            break
        else:
            print("Opción inválida.")

#Menú de acceso
while True:
    print("\n--- MENÚ DE ACCESO ---")
    print("1. Iniciar sesión")
    print("2. Registrar nuevo usuario")
    print("3. Salir")

    opcion = input("Elija una opción (1 a 3): ").strip()

    if opcion == "1":
        usuario = iniciar_sesion()

        if usuario != None:
            menu_principal(usuario)
    elif opcion == "2":
        usuario = registrar_usuario()

        if usuario != None:
            menu_principal(usuario)
    elif opcion == "3":
        print("¡Adiós!")
        break
    else:
        print("Opción no válida, intente de nuevo.")


