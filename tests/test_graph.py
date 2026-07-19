"""
Prueba de integración del grafo principal.

Ejecuta el flujo completo del sistema de agentes utilizando
una consulta de ejemplo.
"""

from __future__ import annotations

from agentes.graph import graph


def main() -> None:
    """
    Ejecuta una consulta de prueba.
    """

    consulta = (
        "¿Cuál es el impacto de los Large Language Models "
        "en la educación?"
    )

    print("=" * 80)
    print("Consulta")
    print("=" * 80)
    print(consulta)

    print("\nEjecutando grafo...\n")

    resultado = graph.invoke(
        {
            "user_query": consulta,
        }
    )

    print("=" * 80)
    print("Respuesta")
    print("=" * 80)

    print(
        resultado.get(
            "final_answer",
            "No se obtuvo respuesta.",
        )
    )


if __name__ == "__main__":
    main()
