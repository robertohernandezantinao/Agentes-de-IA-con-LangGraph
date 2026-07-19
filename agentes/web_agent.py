"""
Agente especializado en búsquedas web.

Este módulo crea un agente basado en Gemini que utiliza
la herramienta de búsqueda Tavily para responder consultas
con información actualizada de Internet.
"""

from langchain.agents import create_agent

from config import llm
from tools import tavily_search_tool

from .prompts import WEB_AGENT_PROMPT


def web_node():
    """
    Crea el agente especializado en búsquedas web.

    Returns
    -------
    CompiledStateGraph
        Agente configurado para utilizar Tavily.
    """

    return create_agent(
        model=llm,
        tools=[tavily_search_tool],
        system_prompt=WEB_AGENT_PROMPT,
        name="web_agent",
    )
