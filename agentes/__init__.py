"""
Paquete de agentes del proyecto.

Este paquete contiene todos los componentes necesarios para construir
el flujo de LangGraph.

Módulos principales
-------------------
- state.py
- prompts.py
- factory.py
- router.py
- supervisor.py
- web_agent.py
- science_agent.py
- assistant_agent.py
- graph.py
"""

from .graph import graph
from .graph import build_graph

__all__ = [
    "graph",
    "build_graph",
]
