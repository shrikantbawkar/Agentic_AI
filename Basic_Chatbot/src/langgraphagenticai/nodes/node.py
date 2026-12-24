from langgraphagenticai.state.state import State

class BasicChatbotNode:
    """
    A basic chatbot node that processes user input and generates responses.
    This class serves as a simple example of how to implement a chatbot node within the LangGraph framework.
    Attributes:
        name (str): The name of the chatbot node.
    Methods:
        process_input(user_input): Processes the user input and returns a response.
    """
    def __init__(self, model):
        self.model = model

    def process_input(self, state:State):
        # Basic processing logic for the chatbot
        return {"messages": self.model.invoke(state["messages"])}
