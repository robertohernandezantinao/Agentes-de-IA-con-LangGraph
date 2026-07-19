"""
Configuración compartida del proyecto.

Este paquete expone:

- settings -> configuración global
- llm -> instancia única del modelo Gemini
"""

from config.llm import llm
from config.settings import settings

__all__ = [
    "llm",
    "settings",
]
