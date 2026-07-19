"""
Herramienta para realizar búsquedas web utilizando Tavily.

Este módulo expone una herramienta de LangChain basada en la biblioteca
oficial `langchain-tavily`.
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_tavily import TavilySearch


PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env", override=False)


# Instancia reutilizable del buscador.
_tavily = TavilySearch(
    api_key=os.getenv("TAVILY_API_KEY", ""),
    max_results=5,
    topic="general",
    search_depth="advanced",
    include_answer=True,
    include_raw_content=False,
)


@tool
def tavily_search_tool(query: str) -> str:
    """
    Busca información reciente en Internet.

    Args:
        query:
            Consulta a buscar.

    Returns:
        Respuesta resumida obtenida desde Tavily.
    """

    try:
        resultado = _tavily.invoke({"query": query})

        if isinstance(resultado, dict):

            if resultado.get("answer"):
                return resultado["answer"]

            resultados = resultado.get("results", [])

            if not resultados:
                return "No se encontraron resultados."

            bloques: list[str] = []

            for indice, item in enumerate(resultados, start=1):

                bloques.append(
                    (
                        f"[{indice}] {item.get('title', 'Sin título')}\n"
                        f"URL: {item.get('url', '')}\n\n"
                        f"{item.get('content', '')}"
                    )
                )

            separador = "\n" + ("=" * 80) + "\n"

            return separador.join(bloques)

        return str(resultado)

    except (RuntimeError, ValueError, ConnectionError, TimeoutError, TypeError) as error:
        # Capture common runtime and network-related errors without catching all exceptions.
        return (
            "No fue posible realizar la búsqueda web.\n"
            f"Detalle del error: {error}"
        )
