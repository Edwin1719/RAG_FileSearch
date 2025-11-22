import os
import time
from typing import List, Dict, Optional
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv(".env")
API_KEY = os.getenv("GOOGLE_API_KE")

# Inicializar el cliente de Gemini
client = genai.Client(api_key=API_KEY)
print("✅ Cliente inicializado correctamente")

def create_file_search_store(display_name: str) -> genai.types.FileSearchStore:
    """Crea un nuevo File Search Store.

    Args:
        display_name: Nombre descriptivo para identificar el store

    Returns:
        FileSearchStore object con información del store creado
    """
    store = client.file_search_stores.create(
        config={'display_name': display_name}
    )

    print(f"✅ Store creado exitosamente")
    print(f"   • Nombre: {store.name}")
    print(f"   • Display Name: {display_name}")

    return store

# Crear nuestro primer store 
store = create_file_search_store("Portafolio - DATABiQ")

# Subir y Indexar Documentos (📑 Documentos: PDF, DOCX, TXT, MD, RTF, Web: HTML, Datos: JSON, CSV, XML)
def upload_file_to_store(
    file_path: str,
    store_name: str,
    display_name: Optional[str] = None,
    custom_metadata: Optional[List[Dict]] = None
) -> bool:
    """
    Sube e indexa un archivo directamente en un File Search Store.

    Args:
        file_path: Ruta local al archivo
        store_name: Nombre del store (ej: 'fileSearchStores/abc123')
        display_name: Nombre para identificar el archivo (opcional)
        custom_metadata: Lista de metadatos personalizados (opcional)

    Returns:
        bool: True si la indexación fue exitosa
    """
    try:
        config = {}
        if display_name:
            config['display_name'] = display_name
        if custom_metadata:
            config['custom_metadata'] = custom_metadata

        print(f"📤 Subiendo: {file_path}...")

        # Iniciar la operación de upload
        operation = client.file_search_stores.upload_to_file_search_store(
            file=file_path,
            file_search_store_name=store_name,
            config=config if config else None
        )

        # Esperar a que la indexación complete
        print(f"⏳ Indexando (esto puede tomar algunos segundos)...")
        while not operation.done:
            time.sleep(5)
            operation = client.operations.get(operation)

        print(f"✅ Archivo indexado: {display_name or file_path}\n")
        return True

    except Exception as e:
        print(f"❌ Error indexando {file_path}: {str(e)}\n")
        return False


# Ejemplo: Crear un documento de prueba y subirlo
upload_file_to_store(
    file_path='DATABiQ.txt',
    store_name=store.name,
    display_name='Guía Completa de File Search',
    custom_metadata=[
        {'key': 'tipo', 'string_value': 'guía'},
        {'key': 'idioma', 'string_value': 'english'},
        {'key': 'version', 'numeric_value': 1}
    ]
)

# Subir múltiples archivos de forma eficiente
def batch_upload_files(
    file_paths: List[str],
    store_name: str,
    metadata_generator: Optional[callable] = None
) -> Dict[str, bool]:
    """
    Sube múltiples archivos de forma secuencial.

    Args:
        file_paths: Lista de rutas a archivos
        store_name: Nombre del store
        metadata_generator: Función que genera metadata para cada archivo

    Returns:
        Dict con el resultado de cada upload (filename: success_bool)
    """
    results = {}

    print(f"📦 Iniciando batch upload de {len(file_paths)} archivos...\n")

    for file_path in file_paths:
        metadata = metadata_generator(file_path) if metadata_generator else None

        success = upload_file_to_store(
            file_path=file_path,
            store_name=store_name,
            display_name=file_path,
            custom_metadata=metadata
        )

        results[file_path] = success

    # Resumen
    successful = sum(1 for v in results.values() if v)
    print(f"\n📊 Resumen: {successful}/{len(file_paths)} archivos indexados exitosamente")

    return results

# Ejemplo: crear y subir varios documentos
# (Descomenta si quieres probar con múltiples archivos)

# archivos = ['doc1.txt', 'doc2.txt', 'doc3.txt']
# results = batch_upload_files(archivos, store.name)

# Realizar Búsquedas Básicas (Ahora que tenemos documentos indexados, podemos hacer consultas en lenguaje natural.)

def search_file_store(
    query: str,
    store_names: List[str],
    model: str = 'gemini-2.5-flash',
    metadata_filter: Optional[str] = None
) -> genai.types.GenerateContentResponse:
    """
    Realiza una búsqueda en uno o más File Search Stores.

    Args:
        query: Pregunta o consulta en lenguaje natural
        store_names: Lista de stores donde buscar
        model: Modelo de Gemini a usar (2.5-flash o 2.5-pro)
        metadata_filter: Filtro opcional de metadata

    Returns:
        Respuesta del modelo con el contenido generado
    """
    # Configurar la herramienta de File Search
    file_search_config = types.FileSearch(
        file_search_store_names=store_names
    )

    if metadata_filter:
        file_search_config.metadata_filter = metadata_filter

    # Hacer la consulta
    response = client.models.generate_content(
        model=model,
        contents=query,
        config=types.GenerateContentConfig(
            tools=[
                types.Tool(
                    file_search=file_search_config
                )
            ]
        )
    )

    return response

# Ejemplo: Consulta básica

# Consulta 1: Precio
print("❓ Pregunta: ¿Cuál es el costo de un servicio de automatizacion?\n")

response = search_file_store(
    query="¿Cuál es el costo de un servicio de automatizacion?",
    store_names=[store.name]
)

print(f"💬 Respuesta:\n{response.text}\n")
print("-" * 80)