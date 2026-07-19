"""
Supervisor del sistema multiagente.

Este módulo centraliza la construcción de la respuesta final
que será entregada al usuario.

Su responsabilidad consiste únicamente en recopilar la salida
del agente ejecutado y almacenarla como respuesta final del
workflow.
"""

from .state import AgentState


def supervisor_node(state: AgentState) -> dict:
    """
    Construye la respuesta final del sistema.

    Parameters
    ----------
    state : AgentState
        Estado actual del workflow.

    Returns
    -------
    dict
        Diccionario con la respuesta final.
    """

    final_answer = (
        state.get("assistant_answer")
        or state.get("web_answer")
        or state.get("science_answer")
        or "No fue posible generar una respuesta."
    )

    return {
        "final_answer": final_answer,
    }
