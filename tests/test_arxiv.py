"""
Prueba básica de la herramienta arXiv.

Ejecutar:

    python -m tests.test_arxiv
"""

from tools.arxiv_tool import arxiv_search_tool


def main() -> None:
    """Ejecuta una búsqueda sencilla en arXiv."""

    consulta = "Large Language Models"

    print("=" * 80)
    print("Consulta:")
    print(consulta)
    print("=" * 80)

    try:
        resultado = arxiv_search_tool.invoke(
            {"query": consulta}
        )

    except Exception as error:  # pylint: disable=broad-except
        print("❌ La herramienta lanzó una excepción.")
        print(error)
        return

    if not resultado:
        print("⚠️ La herramienta no devolvió resultados.")
        return

    print(resultado)

    print()
    print("=" * 80)

    if (
        "Error consultando arXiv" in resultado
        or
        "No fue posible consultar arXiv" in resultado
    ):
        print("⚠️ El código funciona, pero el servidor de arXiv no respondió.")
    else:
        print("✅ Test arXiv finalizado correctamente.")

    print("=" * 80)


if __name__ == "__main__":
    main()
