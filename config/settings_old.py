"""
Configuración general del proyecto.

Este módulo centraliza la carga de variables de entorno y las
constantes de configuración utilizadas por la aplicación.
"""

# Biblioteca estándar
import os

# Bibliotecas de terceros
from dotenv import load_dotenv

# Carga las variables de entorno desde el archivo .env
load_dotenv()

# =============================================================================
# Claves de API
# =============================================================================

# Variables de entorno cargadas desde el archivo .env

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
COHERE_API_KEY = os.getenv("COHERE_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# =============================================================================
# Validación de las claves de API
# =============================================================================
if not GEMINI_API_KEY:
    raise ValueError("No se encontró GEMINI_API_KEY en el archivo .env")

if not TAVILY_API_KEY:
    raise ValueError("No se encontró TAVILY_API_KEY en el archivo .env")

# =============================================================================
# Configuración de Gemini
# =============================================================================

MODEL_NAME = "gemini-2.5-flash"


# =============================================================================
# Configuración de Tavily
# =============================================================================
TAVILY_MAX_RESULTS = 2
TAVILY_SEARCH_DEPTH = "advanced"
# TAVILY_MAX_TOKENS = 1000
