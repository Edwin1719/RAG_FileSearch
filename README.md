# Asistente RAG Profesional con Gemini

Este proyecto es una aplicación web interactiva que implementa un sistema de **Generación Aumentada por Recuperación (RAG)** utilizando la API de Google Gemini. La aplicación permite a los usuarios cargar sus propios documentos y realizar preguntas en lenguaje natural sobre el contenido de dichos documentos, obteniendo respuestas precisas y contextualizadas generadas por un modelo de IA.

## ¿Cómo Funciona?

La aplicación utiliza la funcionalidad de **Búsqueda de Archivos (File Search)** de la API de Gemini para ofrecer "RAG como servicio". El proceso se puede comparar con la creación de una biblioteca personal y especializada para el modelo de IA:

1.  **Carga e Indexación:** Cuando subes tus documentos, la aplicación los procesa y los convierte en representaciones numéricas llamadas *embeddings*. Estos embeddings, que capturan el significado semántico del texto, se almacenan en un **Almacén de Búsqueda de Archivos (`FileSearchStore`)** vectorial y privado en la nube de Google.
2.  **Consulta Semántica:** Cuando haces una pregunta, tu consulta también se convierte en un embedding. El sistema busca en tu almacén los fragmentos de texto cuyos embeddings sean más similares semánticamente a tu pregunta.
3.  **Generación Aumentada:** Los fragmentos de texto más relevantes se adjuntan a tu pregunta como contexto y se envían al modelo Gemini. Esto "aumenta" el conocimiento del modelo, forzándolo a basar su respuesta en la información contenida en tus documentos, en lugar de en su conocimiento preentrenado.

Este enfoque garantiza respuestas altamente fiables y precisas, ideal para dominios de conocimiento muy especializados o para consultar información privada.

## Arquitectura del Proyecto

El proyecto está compuesto por dos componentes principales:

-   `app.py` **(Frontend):**
    -   Una aplicación web construida con **Streamlit** que proporciona la interfaz de usuario.
    -   Gestiona la carga de archivos, muestra el historial del chat y presenta las respuestas del asistente.
    -   Orquesta las llamadas al backend para procesar archivos y obtener respuestas.

-   `agent.py` **(Backend):**
    -   Un módulo que actúa como un cliente para la API de Google Gemini.
    -   Contiene la lógica para crear los almacenes de archivos (`FileSearchStore`), subir y procesar los documentos, y ejecutar las búsquedas semánticas.
    -   Utiliza el paquete `google-genai` para interactuar con los servicios de Gemini.

## Características

-   **Interfaz de Chat Interactiva:** Conversa con tus documentos de forma natural.
-   **Carga de Múltiples Archivos:** Soporta formatos `.pdf`, `.txt`, `.docx`, y `.md`.
-   **Aislamiento de Sesiones:** Cada sesión de carga de archivos crea un almacén de conocimiento separado, garantizando que las conversaciones sean privadas y contextualizadas a los documentos cargados.
-   **Basado en Gemini:** Utiliza los modelos avanzados de Google Gemini (`gemini-1.5-flash`) para la comprensión y generación de lenguaje.

## Cómo Empezar

Sigue estos pasos para ejecutar la aplicación en tu entorno local.

### 1. Prerrequisitos

-   Python 3.9 o superior.
-   Una clave de API de Google Gemini. Puedes obtenerla en [Google AI Studio](https://aistudio.google.com/app/apikey).

### 2. Instalación

1.  **Clona o descarga el repositorio:**
    ```bash
    git clone <URL_DEL_REPOSITORIO>
    cd <NOMBRE_DEL_DIRECTORIO>
    ```

2.  **Crea un entorno virtual (recomendado):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    ```

3.  **Instala las dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

### 3. Configuración

1.  En la raíz del proyecto, crea un archivo llamado `.env`.
2.  Abre el archivo `.env` y añade tu clave de API de Google Gemini de la siguiente manera:

    ```
    GOOGLE_API_KEY="TU_API_KEY_AQUI"
    ```
    Reemplaza `"TU_API_KEY_AQUI"` con tu clave de API real.

## Uso de la Aplicación

1.  **Inicia la aplicación Streamlit:**
    Ejecuta el siguiente comando en tu terminal desde la raíz del proyecto:
    ```bash
    streamlit run app.py
    ```

2.  **Abre la aplicación en tu navegador:**
    La aplicación se abrirá automáticamente en una nueva pestaña de tu navegador. Si no es así, abre la URL que aparece en la terminal (normalmente `http://localhost:8501`).

3.  **Interactúa con el Asistente:**
    -   **Paso 1:** Utiliza la barra lateral izquierda para subir uno o más documentos.
    -   **Paso 2:** Haz clic en el botón **"Procesar Archivos"**. Espera a que el sistema confirme que los archivos han sido procesados.
    -   **Paso 3:** Una vez procesados los archivos, la ventana de chat principal se activará. ¡Ya puedes empezar a hacer preguntas sobre tus documentos!

---

**Desarrollador:** Edwin Quintero Alzate  
**Email:** egqa1975@gmail.com

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/edwinquintero0329/)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Edwin1719)