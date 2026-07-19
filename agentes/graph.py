"""
Construcción del grafo principal de LangGraph.

Este módulo conecta:

Usuario
   │
   ▼
Router
   │
   ├────────► Web Agent
   │
   └────────► Science Agent
                  │
                  ▼
            Assistant Agent
                  │
                  ▼
             Supervisor
                  │
                  ▼
                 END
"""

from langgraph.graph import END
from langgraph.graph import START
from langgraph.graph import StateGraph

from agentes.assistant_agent import assistant_node
from agentes.router import router_node
from agentes.science_agent import science_node
from agentes.state import AgentState
from agentes.supervisor import supervisor_node
from agentes.web_agent import web_node


def build_graph():
    """
    Construye y compila el flujo principal de LangGraph.

    Returns
    -------
    CompiledStateGraph
        Grafo listo para ejecutarse.
    """

    workflow = StateGraph(AgentState)

    # ------------------------------------------------------------------
    # Nodos
    # ------------------------------------------------------------------

    workflow.add_node("router", router_node)
    workflow.add_node("web", web_node)
    workflow.add_node("science", science_node)
    workflow.add_node("assistant", assistant_node)
    workflow.add_node("supervisor", supervisor_node)

    # ------------------------------------------------------------------
    # Inicio
    # ------------------------------------------------------------------

    workflow.add_edge(START, "router")

    # ------------------------------------------------------------------
    # Router
    # ------------------------------------------------------------------

    workflow.add_conditional_edges(
        "router",
        lambda state: state["router_decision"],
        {
            "web": "web",
            "science": "science",
            "assistant": "assistant",
        },
    )

    # ------------------------------------------------------------------
    # Flujo
    # ------------------------------------------------------------------

    workflow.add_edge("web", "supervisor")
    workflow.add_edge("science", "supervisor")
    workflow.add_edge("assistant", "supervisor")

    # ------------------------------------------------------------------
    # Final
    # ------------------------------------------------------------------

    workflow.add_edge("supervisor", END)

    return workflow.compile()


graph = build_graph()
