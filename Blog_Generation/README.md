# Blog Generation

Blog Generation is a small FastAPI application that uses a Groq-hosted language
model and LangGraph to create a blog post from a topic. If a language is
provided, the graph also translates the generated content into Hindi or French.

## Features

- Generate an SEO-friendly title and detailed Markdown content for a topic.
- Optionally translate generated content into Hindi or French.
- Expose blog generation through a FastAPI `POST /blogs` endpoint.
- Inspect the API through FastAPI's Swagger UI.
- Export a LangGraph graph for use with LangGraph Studio / the LangGraph CLI.

## Technology

- Python 3.13 or newer
- FastAPI and Uvicorn
- LangGraph for graph orchestration
- LangChain and `langchain-groq` for model integration
- Groq model: `openai/gpt-oss-120b`
- Pydantic for the blog data model

## Project layout

```text
Blog_Generation/
├── app.py                  # FastAPI application and POST /blogs endpoint
├── langgraph.json          # LangGraph CLI graph and environment configuration
├── request.json            # Example request payloads
├── pyproject.toml           # Project metadata and dependencies
├── requirements.txt         # pip dependency list
├── uv.lock                  # Locked dependency resolution for uv
└── src/
    ├── graphs/
    │   └── graph_builder.py # Topic and language graph definitions
    ├── llms/
    │   └── groqllm.py       # Groq chat model configuration
    ├── nodes/
    │   └── blog_node.py     # Title, content, and translation nodes
    └── states/
        └── blogstate.py     # Blog model and graph state definition
```

## Prerequisites

1. Install Python 3.13 or newer.
2. Install [uv](https://docs.astral.sh/uv/) (recommended) or use pip.
3. Create a Groq API key in your Groq account.
4. (Optional) Create a LangSmith API key if you want to use LangSmith.

## Setup

Run commands from the `Blog_Generation` directory.

### Recommended: uv

```powershell
uv sync
```

This creates or updates the project environment from `pyproject.toml` and
`uv.lock`.

### Alternative: pip

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the `Blog_Generation` directory:

```dotenv
GROQ_API_KEY=your_groq_api_key
LANGCHAIN_API_KEY=your_langsmith_api_key
```

`GROQ_API_KEY` is required to initialize the Groq model. `LANGCHAIN_API_KEY` is
read by the current application and copied to `LANGSMITH_API_KEY`. If LangSmith
is not being used, set it to an empty value rather than omitting the variable:

```dotenv
LANGCHAIN_API_KEY=
```

The `.gitignore` excludes `.env`; do not commit API keys or paste them into
logs, issues, or documentation.

> **Security note:** The current source prints `GROQ_API_KEY` in
> `src/llms/groqllm.py` and prints `LANGCHAIN_API_KEY` in `app.py`. Remove those
> print statements before sharing terminal output or using this app in a
> production environment.

## Run the API

Start the development server from the project directory:

```powershell
uv run uvicorn app:app --reload
```

Or, if the virtual environment is activated:

```powershell
uvicorn app:app --reload
```

The local API is available at `http://127.0.0.1:8000`.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
- OpenAPI schema: `http://127.0.0.1:8000/openapi.json`

Stop the development server with **Ctrl+C** in its terminal.

## API

### `POST /blogs`

Accepts a JSON object with a required non-empty `topic` and an optional
`language`.

#### Generate a blog only

```json
{
  "topic": "Agentic AI"
}
```

When `language` is omitted or empty, the application generates a title and
content without running a translation node.

#### Generate and translate a blog

```json
{
  "topic": "Agentic AI",
  "language": "french"
}
```

Supported language values are `hindi` and `french` (case-insensitive). The app
lowercases the supplied language before routing it through the graph. Other
language values are not supported by the current graph.

#### Example PowerShell request

With the server running:

```powershell
$body = @{
    topic = "Agentic AI"
    language = "french"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/blogs" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

Use `"hindi"` for Hindi translation, or omit the `language` property to skip
translation.

#### Response shape

The endpoint returns the resulting graph state inside a `data` property. A
successful translated request has this general shape:

```json
{
  "data": {
    "topic": "Agentic AI",
    "current_language": "french",
    "blog": {
      "title": "Generated blog title",
      "content": "Generated Markdown blog content, translated when requested"
    }
  }
}
```

The actual generated title and Markdown content vary by model response. For a
request without a language, `current_language` is not set in the graph state.
The translation node preserves the generated title and replaces the content
with its translation.

## Graph behavior

### Topic-only graph

```text
START -> title_creation -> content_generation -> END
```

1. `title_creation` asks the model for a creative, SEO-friendly title.
2. `content_generation` asks the model for detailed Markdown content.

### Language graph

```text
START -> title_creation -> content_generation -> route
                                            ├-> hindi_translation -> END
                                            └-> french_translation -> END
```

The route selects a translation node based on the requested language. Both
translation nodes use the same translation implementation and preserve
Markdown formatting, tone, and style according to the prompt.

## LangGraph CLI / Studio

`langgraph.json` exports the graph named `blog_generator_agent` from
`src/graphs/graph_builder.py` and points the CLI at `.env`. With the
dependencies installed and `.env` configured, start the LangGraph development
server with:

```powershell
uv run langgraph dev
```

The CLI's output shows the local development server and Studio URLs.

## Troubleshooting

- **Missing or invalid Groq key:** Check that `GROQ_API_KEY` is set in the
  project-root `.env`, then restart the server.
- **App fails during startup when `LANGCHAIN_API_KEY` is absent:** The current
  `app.py` assigns this value to `LANGSMITH_API_KEY`; define it, even as an
  empty value, in `.env`.
- **Translation routing error:** Use only `hindi` or `french` as `language`.
- **Module import errors:** Run Uvicorn from the `Blog_Generation` directory so
  imports such as `src.graphs.graph_builder` resolve correctly.
- **Changes to `.env` are not picked up:** Stop and restart the server after
  changing environment variables.

## Current limitations

- Only Hindi and French translation routes are implemented.
- The endpoint has no authentication, rate limiting, or request-size controls;
  do not expose it publicly without adding appropriate protections.
- The Uvicorn `--reload` command is for local development, not production.