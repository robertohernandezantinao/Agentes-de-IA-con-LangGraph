"""
Inicialización del modelo Gemini.

Este módulo expone una única instancia del modelo de lenguaje utilizada por
todo el proyecto.
"""

from __future__ import annotations

from langchain_google_genai import ChatGoogleGenerativeAI

from config.settings import settings

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    api_key=settings.gemini_api_key,
    temperature=0,
)
