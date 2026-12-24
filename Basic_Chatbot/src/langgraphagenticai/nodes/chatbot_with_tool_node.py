from langgraphagenticai.state.state import State

class ChatbotWithToolNode:
    """
    A chatbot with tool node that uses tools to processe user input and generates responses.
    This class serves as a simple example of how to implement a chatbot node with tool 
    within the LangGraph framework.
    Attributes:
        name (str): The name of the chatbot node.
    Methods:
        process_input(user_input): Processes the user input and returns a response.
    """
    def __init__(self, model):
        self.model = model

    # WE ARE NOT USING THIS METHOD. tHIS IS JUST ALTERNATE WAY TO GET THE REPSONSE
    def process_input(self, state:State):
        # Processing logic for the chatbot with tools 

        user_input = state["messages"][-1] if state["messages"] else ""
        llm_response = self.model.invoke([{"role": "user", "content": user_input}])

        tool_response = f"Tool integration for: '{user_input}'"

        return {"messages": [llm_response, tool_response]}

    # WE ARE USING THIS FUNCTION ONLY TO PROCESS THE LOGIC WITH TOOLS
    def create_chatbot(self, tools):
        """
        Chatbot node function
        """

        llm_with_tools = self.model.bind_tools(tools)

        def chatbot_node(state:State):
            """
            Chatbot logic for processing the input state and returning the response
            """

            return {"messages": [llm_with_tools.invoke(state["messages"])]}

        return chatbot_node
