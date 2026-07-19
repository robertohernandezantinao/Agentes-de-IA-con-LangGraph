"""
Configuración global del proyecto.

Este módulo centraliza la carga de variables de entorno utilizadas por la
aplicación. Todas las configuraciones deben obtenerse desde aquí para evitar
duplicación de código y mantener un único punto de mantenimiento.
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

# Carga las variables del archivo .env desde la raíz del proyecto.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
ENV_FILE = PROJECT_ROOT / ".env"
load_dotenv(ENV_FILE, override=False)


class Settings:
    """
    Contiene todas las variables de configuración del proyecto.

    Attributes
    ----------
    gemini_api_key : str
        API Key para Google Gemini.

    tavily_api_key : str
        API Key para Tavily Search.
    """

    def __init__(self) -> None:

        self.gemini_api_key: str = os.getenv("GEMINI_API_KEY", "")
        self.tavily_api_key: str = os.getenv("TAVILY_API_KEY", "")

        self._validate()

    def _validate(self) -> None:
        """
        Verifica que existan las variables de entorno obligatorias.

        Raises
        ------
        ValueError
            Si falta alguna variable requerida.
        """

        if not self.gemini_api_key:
            raise ValueError(
                "No se encontró la variable GEMINI_API_KEY en el archivo .env."
            )

        if not self.tavily_api_key:
            raise ValueError(
                "No se encontró la variable TAVILY_API_KEY en el archivo .env."
            )


settings = Settings()
