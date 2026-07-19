"""
Router del sistema multiagente.

Este módulo decide qué agente debe atender la consulta
del usuario.

Posibles destinos:

- assistant
- web
- science
"""

from langchain_core.messages import HumanMessage

from config import llm

from .state import AgentState
from .prompts import ROUTER_PROMPT


VALID_ROUTES = {
    "assistant",
    "web",
    "science",
}


def router_node(state: AgentState) -> dict:
    """
    Clasifica la consulta del usuario y decide qué agente ejecutar.

    Parameters
    ----------
    state : AgentState
        Estado actual del grafo.

    Returns
    -------
    dict
        Diccionario con la clave ``router_decision``.
    """

    question = state["user_query"]

    response = llm.invoke(
        [
            ("system", ROUTER_PROMPT),
            HumanMessage(content=question),
        ]
    )

    decision = response.content.strip().lower()

    if decision not in VALID_ROUTES:
        decision = "assistant"

    return {
        "router_decision": decision,
    }
