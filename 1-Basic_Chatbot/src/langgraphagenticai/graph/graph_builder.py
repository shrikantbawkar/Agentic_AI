from langgraph.graph import StateGraph
from langgraphagenticai.state.state import State
from langgraph.graph import START, END
from langgraphagenticai.nodes.node import BasicChatbotNode

class Graph_builder:
    def __init__(self, model):
        self.model = model
        self.graphbuilder = StateGraph(State)

    def basic_chatbot_graph(self):
        """
        Builds a basic chatbot graph using the provided model.
        This graph defines the flow of conversation between the user and the system.
        """

        self.chatbot_node = BasicChatbotNode(self.model)

        self.graphbuilder.add_node("chatbot", self.chatbot_node.process_input)
        self.graphbuilder.add_edge(START, "chatbot")
        self.graphbuilder.add_edge("chatbot", END)

    def setup_graph(self, usecase_option: str):
        """
        Sets up the chatbot graph based on the selected use case.
        Currently, it supports only the basic chatbot use case.
        """
        if usecase_option == "Basic Chatbot":
            self.basic_chatbot_graph()

        return self.graphbuilder.compile()