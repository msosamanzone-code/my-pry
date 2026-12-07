# GuardianClima ITBA

Aplicación de consola desarrollada en Python 3 para el **Challenge Tecnológico Integrador "GuardianClima ITBA"** (Grupo 15). Integra gestión de usuarios con validación de contraseñas seguras, consulta meteorológica en tiempo real mediante API externa, persistencia de datos en formato CSV, estadísticas globales de uso y generación de consejos de vestimenta mediante Inteligencia Artificial.

---

## Estructura del Proyecto y Funciones

* `main.py`: Punto de entrada de la aplicación.
  * `controlar_contraseña(clave)`: Valida que la clave cumpla con 5 criterios de seguridad (mínimo 12 caracteres y al menos una mayúscula, una minúscula, un número y un símbolo) y devuelve los errores detectados.
  * `registrar_usuario()`: Verifica que el nombre de usuario no exista en `usuarios_simulados.csv`, exige una contraseña segura brindando sugerencias si es débil y realiza el auto-login.
  * `iniciar_sesion()`: Verifica las credenciales ingresadas contra `usuarios_simulados.csv`.
  * `menu_principal(usuario_actual)`: Controla la navegación entre las 6 opciones principales del sistema una vez iniciada la sesión.
* `clima_actual.py`: Gestión de consultas meteorológicas en tiempo real.
  * `obtener_clima_ciudad_owm(ciudad, api_key)`: Realiza la petición HTTP a la API de OpenWeatherMap manejando errores de autenticación (401), ciudad inexistente (404) y fallos de red.
  * `guardar_en_historial(...)`: Registra cada consulta en `historial_global.csv` creando los encabezados automáticamente si el archivo no existe.
  * `consultar_clima(usuario_actual)`: Orquesta la entrada de ciudad, muestra los datos climáticos en pantalla (temperatura, sensación térmica, condición, humedad y viento en km/h) y guarda el registro.
* `ver_historial_personal.py`: Consulta filtrada del historial del usuario.
  * `ver_historial_personal(usuario_actual)`: Filtra `historial_global.csv` por el usuario activo y la ciudad solicitada, ordenando los resultados de más reciente a más antiguo.
* `estadisticas_globales_e_historial.py`: Análisis global de uso.
  * `estadisticas_globales()`: Recorre `historial_global.csv` para calcular el total de consultas, la temperatura promedio global y la ciudad más consultada, verificando el CSV fuente para los gráficos.
* `consejo_IA.py`: Asistente de vestimenta con Inteligencia Artificial.
  * `ultima_consulta(usuario_actual, archivo)`: Busca la última consulta climática registrada por el usuario logueado en `historial_global.csv`.
  * `obtener_consejo_ia(api_key, temperatura, condicion_clima, viento, humedad)`: Construye el prompt con los datos climáticos y consulta la API de Google Gemini (`gemini-3.5-flash-lite`) capturando excepciones sin interrumpir la app.
  * `menu_ia(usuario_actual)`: Valida la clave de API, recupera la última consulta del usuario y muestra la recomendación generada.
* `acerca_de.py`: Documentación interna en consola.
  * `acerca_de()`: Presenta la guía de uso de ambos menús, la explicación de la arquitectura interna (incluyendo la advertencia educativa sobre simulación de usuarios frente al uso real de *hashing*) y los integrantes del equipo.
* `usuarios_simulados.csv`: Archivo CSV de registro de usuarios (`username`, `password_simulada`).
* `historial_global.csv`: Archivo CSV consolidado con todas las consultas climáticas realizadas por los usuarios.
* `.env.example`: Plantilla de ejemplo con las variables de entorno requeridas para ejecutar la aplicación.

---

## Requisitos e Instalación del Entorno

1. **Python 3.x** instalado en el sistema.
2. Descargar y descomprimir el archivo `.zip` del proyecto, y abrir una terminal dentro de la carpeta raíz.
3. *(Opcional recomendado)* Crear y activar un entorno virtual:
   ```bash
   python -m venv .venv
   # En Windows:
   .venv\Scripts\activate
   # En macOS / Linux:
   source .venv/bin/activate
   ```
4. **Instalar las librerías necesarias** ejecutando:
   ```bash
   pip install requests python-dotenv google-genai
   ```

---

## Configuración de API Keys (`.env`)

La aplicación utiliza dos servicios externos con capa gratuita:

1. **OpenWeatherMap (API de Clima):** Obtener una API Key gratuita creando una cuenta en https://openweathermap.org/ (sección *API keys* del perfil).
2. **Google Gemini (API de IA Generativa):** Se utiliza el SDK oficial `google-genai` con el modelo gratuito **`gemini-3.5-flash-lite`**. Obtener una API Key gratuita en https://aistudio.google.com/.

### Pasos para configurar las claves:
1. En la carpeta raíz del proyecto, copiar o renombrar el archivo `.env.example` a `.env`.
2. Abrir `.env` y completar ambas variables con sus respectivas claves reales (sin comillas):
   ```env
   OPENWEATHER_API_KEY=tu_api_key_de_openweathermap
   GEMINI_API_KEY=tu_api_key_de_google_ai_studio
   ```
*(Por seguridad, el archivo `.env` real no se incluye en la entrega y está listado en `.gitignore`).*

---

## Ejecución de la Aplicación

Desde la terminal, ubicado en la carpeta del proyecto, ejecutar:

```bash
python main.py
```

---

## Flujo de Navegación y Menús

### 1. Menú de Acceso (Pre-Login)
* **1. Iniciar sesión:** Solicita nombre de usuario y contraseña, verificando las credenciales en `usuarios_simulados.csv`.
* **2. Registrar nuevo usuario:** Verifica que el nombre de usuario no exista previamente y valida que la contraseña cumpla con 5 criterios de seguridad (mínimo 12 caracteres, al menos una mayúscula, una minúscula, un número y un símbolo), guiando al usuario con recomendaciones si la clave es débil. Tras un registro exitoso, ingresa automáticamente al Menú Principal.
* **3. Salir:** Finaliza la ejecución del programa.

### 2. Menú Principal (Post-Login)
* **1. Consultar clima actual:** Solicita una ciudad, obtiene temperatura, sensación térmica, condición climática, humedad y velocidad del viento (en km/h) desde OpenWeatherMap, muestra los resultados y agrega la fila en `historial_global.csv`.
* **2. Mi historial personal de consultas por ciudad:** Solicita una ciudad y muestra todas las consultas registradas por el usuario logueado para esa ciudad, ordenadas de la más reciente a la más antigua.
* **3. Estadísticas globales de uso:** Recorre `historial_global.csv` para calcular el número total de consultas, la temperatura promedio global y la ciudad más consultada, dejando verificado el archivo CSV utilizado para generar los gráficos externos en Excel/Google Sheets.
* **4. Consejo IA - ¿Cómo me visto hoy?:** Envía los parámetros meteorológicos de la última consulta del usuario a Google Gemini (`gemini-3.5-flash-lite`) para recibir un consejo breve de vestimenta. Ante errores de cuota (429), modelo o conexión, captura la excepción y continúa la ejecución sin interrupciones.
* **5. Acerca de...:** Muestra la descripción funcional de la aplicación, el detalle de su arquitectura interna (validación de contraseñas, advertencia de simulación y mención al *hashing*, persistencia en CSV y conexión a APIs) y los integrantes del grupo.
* **6. Cerrar sesión:** Finaliza la sesión actual y regresa al Menú de Acceso.

---

## Equipo de Desarrollo — Grupo 15

* Elisa Sola
* Marcelino Guerrini
* Martina Sosa
* Thomas Fornes