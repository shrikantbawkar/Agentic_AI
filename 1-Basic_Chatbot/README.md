# LangGraph Agentic AI Basic Chatbot

A small conversational chatbot built with Streamlit, LangGraph, LangChain, and
Groq. The Streamlit interface lets you choose a Groq model, enter your API key,
and chat with the selected model.

## Features

- Streamlit chat interface with a configurable page title.
- Groq chat model selection from the project configuration file.
- A LangGraph state graph that passes conversation messages to the model.
- Multi-turn conversation context retained for the lifetime of the current
  Streamlit session.

## Requirements

- Python 3.13 or newer.
- [uv](https://docs.astral.sh/uv/) for dependency management.
- A Groq API key and network access to the Groq API.

The Python version and package dependencies are declared in `pyproject.toml`;
`uv.lock` pins the resolved dependency versions.

## Installation and startup

Run these commands from the `1-Basic_Chatbot` project directory:

```powershell
uv sync
uv run streamlit run app.py
```

Streamlit prints the local URL when the server starts. By default, it is
`http://localhost:8501`.

To use a different port:

```powershell
uv run streamlit run app.py --server.port 8502
```

## Using the chatbot

1. Select a Groq model in the sidebar.
2. Enter your Groq API key in the password field.
3. Select the `Basic Chatbot` use case.
4. Enter a message in the chat input and submit it.
5. Continue chatting; previous turns in this Streamlit session are included
   when the next message is sent to the model.

The current UI supports Groq as its LLM provider and `Basic Chatbot` as its
use case. The model selector is populated from the configuration file described
below.

## Configuration

The UI configuration is in
[`src/langgraphagenticai/ui/uniconfigfile.ini`](src/langgraphagenticai/ui/uniconfigfile.ini).
The application loads this file relative to the configuration module, so
startup does not depend on the current working directory.

| Setting | Purpose |
| --- | --- |
| `PAGE_TITLE` | Title displayed in the Streamlit page. |
| `LLM_OPTION` | LLM provider options. The current application supports `groq`. |
| `USECASE_OPTION` | Chatbot use-case options. The current graph supports `Basic Chatbot`. |
| `GROC_MODEL_OPTION` | Comma-separated Groq model IDs shown in the sidebar. |

For example, add model IDs as a comma-separated list:

```ini
GROC_MODEL_OPTION = provider/model-one, provider/model-two
```

`GROC_MODEL_OPTION` is the key currently used by the application. If you rename
it, update the corresponding lookup in
`src/langgraphagenticai/ui/streamlitui/loadui.py` as well.

## Conversation history and state

The graph state is defined in
`src/langgraphagenticai/state/state.py`. Its `messages` field uses LangGraph's
`add_messages` reducer, allowing new messages to be added to the conversation.

The UI stores LangChain message objects in
`st.session_state.chat_history`. For each submitted prompt, the graph receives
the full existing history plus the new human message. After a successful model
response, the UI appends both the human message and assistant response to the
existing history and renders the conversation on subsequent Streamlit reruns.

History is **session-scoped and in memory**. It is not stored in a database or
LangGraph checkpointer, so it is not durable across a new Streamlit session or
application restart. The full history is sent on each turn and is not currently
trimmed or summarized.

## Project structure

```text
app.py
src/
  langgraphagenticai/
    main.py                         # Streamlit application entry point
    graph/graph_builder.py          # Defines and compiles the LangGraph
    state/state.py                  # Graph conversation state
    nodes/node.py                   # Calls the selected chat model
    LLMs/groqllm.py                 # Creates the Groq chat model
    ui/
      uniconfigfile.py              # Reads the INI configuration
      uniconfigfile.ini             # Page, provider, use-case, and model options
      streamlitui/
        loadui.py                   # Page and sidebar controls
        display_result.py           # Runs the graph and displays each turn
```

### Request flow

1. `app.py` calls `loadAgenticAIUI()` in `main.py`.
2. The Streamlit UI loads its controls and renders the current session history.
3. On submission, the application creates a Groq model and builds the selected
   graph.
4. The graph node invokes the model with the full `messages` list.
5. The UI appends and displays the new user and assistant messages.

## Troubleshooting

### API key or model errors

Confirm that a Groq model is selected and that the API key is valid. The key is
entered in the sidebar and is needed to call the Groq service.

### Configuration file or option is missing

Check that `src/langgraphagenticai/ui/uniconfigfile.ini` exists and that the
required setting names are present. Model options must be comma-separated.

### `Error setting up chatbot graph: 'messages'`

The graph state, node input, and graph invocation must all use the `messages`
key. The state schema should retain the `add_messages` reducer so each turn is
combined with the conversation state.

### Conversation history disappeared

History is only retained in the active Streamlit session. Starting a new
session or restarting the application clears it. Persistent history would
require adding a durable store, such as a database or a LangGraph checkpointer.