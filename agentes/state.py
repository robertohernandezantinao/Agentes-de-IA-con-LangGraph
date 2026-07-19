"""
Definición del estado compartido del grafo de agentes.

Este módulo contiene el TypedDict utilizado por LangGraph para intercambiar
información entre los distintos nodos del flujo.
"""

from __future__ import annotations

from typing import TypedDict


class AgentState(TypedDict):
    """
    Estado compartido entre los nodos del grafo.

    Attributes:
        user_query:
            Consulta original realizada por el usuario.

        router_decision:
            Decisión tomada por el router acerca del agente que debe ejecutarse.

        web_answer:
            Respuesta generada por el agente especializado en búsquedas web.

        scientific_answer:
            Respuesta generada por el agente especializado en artículos
            científicos (arXiv).

        final_answer:
            Respuesta final preparada por el supervisor.
    """

    user_query: str

    router_decision: str

    web_answer: str

    scientific_answer: str

    final_answer: str
