"""
Interfaz gráfica del proyecto utilizando Gradio.
"""

from __future__ import annotations

import gradio as gr

from agentes import graph


def run_graph(user_query: str) -> str:
    """
    Ejecuta el grafo principal y devuelve la respuesta final.

    Parameters
    ----------
    user_query : str
        Pregunta realizada por el usuario.

    Returns
    -------
    str
        Respuesta generada por el sistema.
    """

    try:

        result = graph.invoke(
            {
                "user_query": user_query,
            }
        )

        return result.get(
            "final_answer",
            "No fue posible generar una respuesta.",
        )

    except (ValueError, KeyError, RuntimeError) as error:

        return (
            "❌ Ocurrió un error durante la ejecución.\n\n"
            f"{error}"
        )


def create_interface() -> gr.Interface:
    """
    Crea la interfaz Gradio.

    Returns
    -------
    gr.Interface
    """

    return gr.Interface(
        fn=run_graph,
        inputs=gr.Textbox(
            label="Pregunta",
            placeholder="Escribe aquí tu consulta...",
            lines=3,
        ),
        outputs=gr.Markdown(
            label="Respuesta",
        ),
        title="Agentes de IA con LangGraph",
        description=(
            "Sistema multiagente construido con "
            "LangGraph, LangChain y Gemini."
        ),
        theme=gr.themes.Soft(),
    )


app = create_interface()


def launch_app() -> None:
    """
    Inicia la aplicación Gradio.
    """
    app.launch()


if __name__ == "__main__":
    launch_app()


if __name__ == "__main__":
    app.launch()
