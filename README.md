# Agentes de IA con LangGraph

> Desarrollo del curso **Agentes de IA con LangGraph**, donde se construyen agentes inteligentes utilizando **LangChain**, **LangGraph** y **Google Gemini**, integrando herramientas externas, agentes ReAct, arquitecturas multiagente, flujos de trabajo basados en grafos y una interfaz web desarrollada con **Gradio**.

---

## 📖 Descripción

Este repositorio contiene el desarrollo completo del curso **Agentes de IA con LangGraph**.

Durante el proyecto se construyen progresivamente distintos tipos de agentes de Inteligencia Artificial utilizando el framework **LangChain** junto con **LangGraph**, permitiendo que un modelo de lenguaje no solo responda preguntas, sino que también pueda razonar, decidir qué herramientas utilizar, consultar información actualizada desde Internet y coordinar múltiples agentes especializados.

El proyecto evoluciona desde una simple interacción con **Google Gemini** hasta una arquitectura multiagente completamente orquestada mediante grafos de ejecución.

---

# 🎯 Objetivos del proyecto

* Configurar un entorno de desarrollo para trabajar con LLMs.
* Integrar Google Gemini mediante LangChain.
* Crear prompts reutilizables utilizando PromptTemplate.
* Equipar un LLM con herramientas externas (Tools).
* Implementar agentes autónomos mediante el patrón **ReAct**.
* Construir agentes especializados.
* Diseñar flujos de trabajo mediante LangGraph.
* Crear arquitecturas multiagente.
* Implementar agentes supervisores.
* Implementar agentes enrutadores (Router Agents).
* Construir una interfaz gráfica utilizando Gradio.

---

# 🚀 Funcionalidades desarrolladas

✅ Integración con Google Gemini

✅ Uso de PromptTemplate

✅ Construcción de cadenas (Chains)

✅ Integración con herramientas (Tools)

✅ Búsquedas web mediante Tavily

✅ Búsquedas científicas utilizando arXiv

✅ Agentes ReAct

✅ Agentes especializados

✅ Arquitectura Multiagente

✅ Supervisor de respuestas

✅ Router inteligente

✅ Workflows con LangGraph

✅ Visualización del grafo

✅ Interfaz web con Gradio

---

# 🛠️ Tecnologías utilizadas

| Tecnología    | Uso                               |
| ------------- | --------------------------------- |
| Python        | Lenguaje principal                |
| Google Gemini | Modelo de lenguaje (LLM)          |
| LangChain     | Framework para aplicaciones LLM   |
| LangGraph     | Orquestación mediante grafos      |
| Tavily Search | Búsquedas web                     |
| arXiv         | Consulta de artículos científicos |
| Gradio        | Interfaz Web                      |
| Google Colab  | Entorno de desarrollo             |

---

# 📦 Bibliotecas utilizadas

```bash
pip install -U langchain
pip install -U langgraph
pip install -U google-generativeai
pip install -U langchain-google-genai
pip install -U langchain-community
pip install arxiv
pip install gradio
```

---

# 🔑 Configuración

El proyecto utiliza dos claves API.

## Google Gemini

Obtener una API Key desde:

https://aistudio.google.com/

Guardar la clave como:

```
GEMINI_API_KEY
```

## 📦 Instalación

Clona el repositorio:

```bash
git clone https://github.com/robertohernandezantinao/Agentes-de-IA-con-LangGraph.git
cd Agentes-de-IA-con-LangGraph
```

Crea el entorno virtual:

```bash
py -3.11 -m venv .venv-gemini-3
```

Actívalo:

```bash
.\.venv-gemini-3\Scripts\Activate.ps1
```

Instala las dependencias principales:

```bash
pip install -r requirements.txt
```

Si deseas reproducir exactamente el entorno utilizado durante el desarrollo del proyecto:

```bash
pip install -r requirements-lock.txt
```

---

## Tavily

Crear una cuenta en:

https://tavily.com

Guardar la clave como:

```
TAVILY_API_KEY
```

---

# 📁 Estructura del proyecto

```text
.
├── agentes_ia.py
├── README.md
└── recursos/
```

---

# 🧠 Arquitectura general

```text
                Usuario
                   │
                   ▼
             Google Gemini
                   │
        ┌──────────┴──────────┐
        │                     │
        ▼                     ▼
  LangChain             PromptTemplate
        │
        ▼
     Herramientas
        │
        ▼
     LangGraph
        │
        ▼
 ┌─────────────────────┐
 │ Router Inteligente  │
 └─────────────────────┘
        │
   ┌────┴─────┐
   │          │
   ▼          ▼
Agente Web  Agente Científico
   │          │
   └────┬─────┘
        ▼
 Supervisor
        │
        ▼
Respuesta Final
        │
        ▼
     Gradio UI
```

---

# 🤖 Agentes implementados

## 1. Agente Web

Especializado en realizar búsquedas mediante Tavily.

Responsabilidades:

* Consultar Internet.
* Obtener resultados actualizados.
* Analizar información.
* Entregar enlaces utilizados.

---

## 2. Agente Científico

Especializado en consultar artículos académicos.

Fuente utilizada:

* arXiv

Responsabilidades:

* Buscar publicaciones científicas.
* Obtener títulos.
* Resúmenes.
* Autores.
* Referencias.

---

## 3. Agente Router

Analiza la consulta del usuario y decide automáticamente qué agente ejecutar.

Puede seleccionar:

* Web Search
* Scientific Search

---

## 4. Supervisor

Responsable de:

* Recibir los resultados.
* Unificarlos.
* Formatear la respuesta.
* Entregar una respuesta coherente.

---

# 🔄 Flujo de trabajo

```mermaid
flowchart TD

A[Usuario]

A --> B[Router]

B -->|Consulta general| C[Agente Web]

B -->|Consulta científica| D[Agente Científico]

C --> E[Supervisor]

D --> E

E --> F[Respuesta Final]
```

---

# 🏗️ Evolución del proyecto

Durante el curso el proyecto evoluciona en distintas etapas.

## Primera etapa

LLM simple

```text
Usuario
   │
   ▼
Gemini
```

---

## Segunda etapa

LLM + Tool

```text
Usuario

↓

Gemini

↓

Tavily Search
```

---

## Tercera etapa

Agente ReAct

```text
Usuario

↓

ReAct Agent

↓

Tool

↓

Respuesta
```

---

## Cuarta etapa

Multiagente

```text
Usuario

↓

Router

↓

Web Agent

↓

Scientific Agent

↓

Supervisor

↓

Respuesta
```

---

## Quinta etapa

Interfaz Web

```text
Usuario

↓

Gradio

↓

LangGraph

↓

Respuesta
```

---

# 🧩 Conceptos aprendidos

Durante el desarrollo del proyecto se aplican conceptos como:

* Large Language Models (LLM)
* Prompt Engineering
* PromptTemplate
* Output Parsers
* LangChain Chains
* Tools
* Tool Calling
* ReAct
* AI Agents
* Multi-Agent Systems
* StateGraph
* Nodes
* Edges
* Conditional Edges
* TypedDict
* Workflow Orchestration
* Router Agents
* Supervisor Agents
* Gradio

---

# 📚 Arquitectura de LangGraph

El proyecto utiliza un **StateGraph**, donde cada nodo representa una tarea específica.

```text
START

↓

Router

↓

Web Agent
        \
         \
          Supervisor

         /
Scientific Agent

↓

END
```

---

# 💡 Herramientas utilizadas

## Tavily

Permite realizar búsquedas actualizadas en Internet.

Utilizado para:

* noticias
* documentación
* información general

---

## arXiv

Repositorio científico utilizado para obtener:

* papers
* investigaciones
* artículos

---

## Google Gemini

Modelo encargado de:

* razonar
* interpretar
* resumir
* generar respuestas

---

# 💻 Ejemplo de uso

```python
resultado = app.invoke({
    "user_query": "¿Cuál es el impacto de la IA en la educación?"
})

print(resultado["final_answer"])
```

---

# 🖥️ Interfaz Gradio

La aplicación incluye una interfaz web desarrollada con **Gradio**, donde el usuario únicamente debe escribir una pregunta para que el sistema ejecute automáticamente todo el flujo de LangGraph.

Características:

* Entrada de texto.
* Respuesta en formato Markdown.
* Ejecución del grafo.
* Selección automática del agente.
* Respuesta consolidada.

---

# 📸 Capturas

Puedes agregar imágenes como:

```
/images

inicio.png

workflow.png

gradio.png

router.png
```

y luego mostrarlas aquí.

---

# 📈 Posibles mejoras

* Integración con OpenAI.
* Integración con Claude.
* Integración con Ollama.
* Persistencia de memoria.
* Historial de conversaciones.
* Uso de bases vectoriales.
* RAG (Retrieval-Augmented Generation).
* Agentes especializados adicionales.
* Integración con bases de datos SQL.
* Integración con APIs REST.
* Streaming de respuestas.
* Despliegue en la nube.

---

# 📖 Aprendizajes obtenidos

Durante este proyecto se aprendió a:

* Configurar Google Gemini con LangChain.
* Construir prompts reutilizables.
* Crear cadenas de procesamiento.
* Integrar herramientas externas.
* Implementar agentes ReAct.
* Diseñar agentes especializados.
* Construir grafos con LangGraph.
* Compartir información mediante estados.
* Implementar nodos y transiciones.
* Utilizar ruteo condicional.
* Crear agentes supervisores.
* Orquestar sistemas multiagente.
* Desarrollar una interfaz web con Gradio.

---

# 👨‍💻 Autor

**Roberto Hernández**

Proyecto desarrollado como parte del curso:

**Agentes de IA con LangGraph**

---

# 📄 Licencia

Este proyecto fue desarrollado con fines educativos como parte del curso **Agentes de IA con LangGraph**.

El código puede utilizarse como referencia para aprendizaje, experimentación y desarrollo de aplicaciones basadas en agentes de Inteligencia Artificial.
