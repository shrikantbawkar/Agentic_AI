from langgraph.graph.message import add_messages
from typing import Annotated
from langchain_core.messages import AnyMessage
from typing_extensions import TypedDict

class State(TypedDict):
    """
    Represents the state of the chatbot, including user messages and system responses.
    This class is used to maintain the conversation context and manage the flow of interactions.
    """
    messages: Annotated[list[AnyMessage], add_messages]