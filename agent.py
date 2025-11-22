
import os
import time
from typing import List, Dict, Optional
from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables from the root .env file
load_dotenv(".env")
API_KEY = os.getenv("GOOGLE_API_KEY")

# Initialize the Gemini client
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

        # Start the upload operation
        operation = client.file_search_stores.upload_to_file_search_store(
            file=file_path,
            file_search_store_name=store_name,
            config=config if config else None
        )

        # Wait for indexing to complete
        print(f"⏳ Indexando (esto puede tomar algunos segundos)...")
        while not operation.done:
            time.sleep(5)
            operation = client.operations.get(operation)

        print(f"✅ Archivo indexado: {display_name or file_path}\n")
        return True

    except Exception as e:
        print(f"❌ Error indexando {file_path}: {str(e)}\n")
        return False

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
        model: Modelo de Gemini a usar (1.5-flash-latest o 1.5-pro-latest)
        metadata_filter: Filtro opcional de metadata

    Returns:
        Respuesta del modelo con el contenido generado
    """
    # Configure the File Search tool
    file_search_config = types.FileSearch(
        file_search_store_names=store_names
    )

    if metadata_filter:
        file_search_config.metadata_filter = metadata_filter

    # Make the query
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
