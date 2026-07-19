"""
Agente conversacional general.
"""

from __future__ import annotations

from langchain.agents import create_agent

from config import llm

from .prompts import ASSISTANT_AGENT_PROMPT
from .state import AgentState


# ---------------------------------------------------------------------
# Instancia única del agente.
# Se crea una sola vez al importar el módulo.
# ---------------------------------------------------------------------

assistant_agent = create_agent(
    model=llm,
    tools=[],
    system_prompt=ASSISTANT_AGENT_PROMPT,
    name="assistant_agent",
)


# ---------------------------------------------------------------------
# Nodo para LangGraph.
# ---------------------------------------------------------------------

def assistant_node(state: AgentState) -> dict:
    """
    Ejecuta el agente conversacional.

    Parameters
    ----------
    state : AgentState

    Returns
    -------
    dict
    """

    resultado = assistant_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": state["user_query"],
                }
            ]
        }
    )

    mensaje = resultado["messages"][-1].content

    return {
        "final_answer": mensaje,
    }
