"""
Herramienta para consultar artículos científicos en arXiv.

Este módulo expone una herramienta de LangChain utilizando la biblioteca
oficial de arXiv.
"""

from __future__ import annotations

import arxiv
from langchain_core.tools import tool


@tool
def arxiv_search_tool(query: str) -> str:
    """
    Busca artículos científicos relacionados con una consulta.

    Args:
        query:
            Tema o consulta a buscar.

    Returns:
        Una cadena con los artículos encontrados y sus datos principales.
    """

    search = arxiv.Search(
        query=query,
        max_results=5,
        sort_by=arxiv.SortCriterion.Relevance,
    )

    client = arxiv.Client()

    resultados: list[str] = []

    try:

        for articulo in client.results(search):

            autores = [autor.name for autor in articulo.authors]

            autores_texto = ", ".join(autores[:3])

            if len(autores) > 3:
                autores_texto += ", et al."

            resumen = articulo.summary.strip()

            if len(resumen) > 600:
                resumen = resumen[:600].rstrip() + "..."

            resultados.append(
                (
                    f"Título:\n"
                    f"{articulo.title}\n\n"
                    f"Autores:\n"
                    f"{autores_texto}\n\n"
                    f"Publicado:\n"
                    f"{articulo.published.date()}\n\n"
                    f"Resumen:\n"
                    f"{resumen}\n\n"
                    f"PDF:\n"
                    f"{articulo.pdf_url}"
                )
            )

    except arxiv.ArxivError as error:
        return (
            "No fue posible consultar arXiv.\n"
            f"Detalle del error: {error}"
        )

    if not resultados:
        return "No se encontraron artículos."

    separador = "\n" + ("=" * 80) + "\n"

    return separador.join(resultados)
