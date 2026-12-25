# Agentic AI Applications

This repository contains two independent applications that demonstrate
LLM-powered workflows with LangGraph and Groq:

1. **AI Chatbot** — a Streamlit chat application with a standard conversational
   mode and a web-search-enabled mode.
2. **Blog Generation** — a FastAPI service that generates a blog from a topic
   and can translate the result into Hindi or French.

Each application has its own dependencies, configuration, startup steps, and
detailed documentation. Run setup and start commands from that application's
directory.

## Applications

### 1. AI Chatbot

An interactive chatbot built with **Streamlit**, **LangGraph**, and **Groq**.
Choose a Groq model, provide its API key in the sidebar, and chat with
conversation history retained for the current Streamlit session.

**Product features**

- **Basic Chatbot:** multi-turn conversations with the selected Groq model.
- **Chatbot with Web:** can use Tavily web search to retrieve information for a
  response; this mode requires a Tavily API key.
- Selectable model options configured in the app's INI file.
- Chat-style interface with in-session conversation history.

**Run locally**

```powershell
cd AI_Chatbot
uv sync
uv run streamlit run app.py
```

By default, Streamlit serves the app at `http://localhost:8501`.

See the [AI Chatbot README](./AI_Chatbot/README.md) for detailed setup,
configuration, usage, and troubleshooting instructions.

### 2. Blog Generation

A blog-writing application built with **FastAPI**, **LangGraph**, and **Groq**.
Submit a topic to generate a title and detailed Markdown article, optionally
requesting translation.

**Product features**

- Generate a creative, SEO-friendly title and detailed blog content.
- Optionally translate content into **Hindi** or **French**.
- HTTP API at `POST /blogs` for integrating blog generation into other tools.
- Interactive API documentation through FastAPI's Swagger UI.
- LangGraph CLI / Studio graph configuration for inspecting the workflow.

**Run locally**

```powershell
cd Blog_Generation
uv sync
uv run uvicorn app:app --reload
```

The API is available at `http://127.0.0.1:8000`; open
`http://127.0.0.1:8000/docs` for Swagger UI.

See the [Blog Generation README](./Blog_Generation/README.md) for detailed
setup, environment variables, API examples, graph behavior, and troubleshooting.

## Requirements at a glance

- Python 3.13 or newer.
- [uv](https://docs.astral.sh/uv/) is the recommended dependency manager.
- A Groq API key is required by both applications.
- A Tavily API key is additionally required for the AI Chatbot's web-search mode.

The applications use separate Python project environments. Install dependencies
and configure secrets independently in each application directory; never commit
API keys or share them in logs.
