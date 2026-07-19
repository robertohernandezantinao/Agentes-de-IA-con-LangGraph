"""
Fábrica de agentes del proyecto.

Este módulo centraliza la creación de todos los agentes utilizando la API
moderna de LangChain 1.x.

Ningún otro módulo debe llamar directamente a `create_agent()`.
"""

from __future__ import annotations

from langchain.agents import create_agent

from config.llm import llm

from tools import (
    arxiv_search_tool,
    tavily_search_tool,
)

from .prompts import (
    ASSISTANT_PROMPT,
    SCIENCE_AGENT_PROMPT,
    WEB_AGENT_PROMPT,
)


def create_web_agent():
    """
    Crea el agente especializado en búsquedas web.

    Returns:
        CompiledStateGraph:
            Agente configurado con la herramienta Tavily.
    """

    return create_agent(
        model=llm,
        tools=[tavily_search_tool],
        system_prompt=WEB_AGENT_PROMPT,
        name="web_agent",
    )


def create_science_agent():
    """
    Crea el agente especializado en búsquedas científicas.

    Returns:
        CompiledStateGraph:
            Agente configurado con la herramienta arXiv.
    """

    return create_agent(
        model=llm,
        tools=[arxiv_search_tool],
        system_prompt=SCIENCE_AGENT_PROMPT,
        name="science_agent",
    )


def create_assistant_agent():
    """
    Crea el asistente general del proyecto.

    Puede utilizar cualquiera de las herramientas disponibles.

    Returns:
        CompiledStateGraph:
            Agente general.
    """

    return create_agent(
        model=llm,
        tools=[
            tavily_search_tool,
            arxiv_search_tool,
        ],
        system_prompt=ASSISTANT_PROMPT,
        name="assistant_agent",
    )
