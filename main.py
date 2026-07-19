"""
Punto de entrada principal del proyecto.

Ejecuta la interfaz gráfica basada en Gradio.
"""

from ui.gradio_app import launch_app


def main() -> None:
    """
    Inicia la aplicación.
    """
    launch_app()


if __name__ == "__main__":
    main()
