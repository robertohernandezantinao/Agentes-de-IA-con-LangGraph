"""
Agente especializado en búsqueda de artículos científicos.

Este módulo crea un agente basado en Gemini que utiliza
la herramienta oficial de arXiv para recuperar artículos
científicos relacionados con la consulta del usuario.
"""

from langchain.agents import create_agent

from config import llm
from tools import arxiv_search_tool

from .prompts import SCIENCE_AGENT_PROMPT


def science_node():
    """
    Crea el agente especializado en búsquedas científicas.

    Returns
    -------
    CompiledStateGraph
        Agente configurado para consultar arXiv.
    """

    return create_agent(
        model=llm,
        tools=[arxiv_search_tool],
        system_prompt=SCIENCE_AGENT_PROMPT,
        name="science_agent",
    )
