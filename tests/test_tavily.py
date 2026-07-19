"""
Prueba básica de la herramienta Tavily.

Ejecutar:

    python tests/test_tavily.py
"""

from tools.tavily_tool import tavily_search_tool


def main() -> None:
    """Ejecuta una búsqueda sencilla utilizando Tavily."""

    consulta = "¿Qué es LangGraph?"

    print("=" * 80)
    print("Consulta:")
    print(consulta)
    print("=" * 80)

    try:
        resultado = tavily_search_tool.invoke({"query": consulta})

    except Exception as error:  # pylint: disable=broad-exception-caught
        print("La prueba falló.")
        print(error)
        return

    if not resultado:
        print("La herramienta no devolvió resultados.")
        return

    print(resultado)

    print("\n")
    print("=" * 80)
    print("✅ Test Tavily finalizado correctamente.")
    print("=" * 80)


if __name__ == "__main__":
    main()
