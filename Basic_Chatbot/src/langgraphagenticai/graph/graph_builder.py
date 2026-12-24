from langgraph.graph import StateGraph
from langgraphagenticai.state.state import State
from langgraph.graph import START, END
from langgraphagenticai.nodes.node import BasicChatbotNode
from langgraphagenticai.nodes.chatbot_with_tool_node import ChatbotWithToolNode
from langgraphagenticai.tools.search_tool import get_tools, create_tool_node
from langgraph.prebuilt import tools_condition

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

    def chatbot_with_tools_graph(self):
        """
        Builds a advance chatbot graph using the tools like tavely etc.
        This graph defines the flow of conversation between the user and 
        the system with connected tools.
        """

        tools = get_tools()
        tool_node = create_tool_node(tools)

        self.chatbot_node = ChatbotWithToolNode(self.model)
        create_chatbot_node = self.chatbot_node.create_chatbot(tools=tools)

        self.graphbuilder.add_node("chatbot", create_chatbot_node)
        self.graphbuilder.add_node("tools", tool_node)
        
        self.graphbuilder.add_edge(START, "chatbot")
        self.graphbuilder.add_conditional_edges("chatbot", tools_condition)
        self.graphbuilder.add_edge("tools", "chatbot")
        self.graphbuilder.add_edge("chatbot", END)

    def setup_graph(self, usecase_option: str):
        """
        Sets up the chatbot graph based on the selected use case.
        Currently, it supports only the basic chatbot use case.
        """
        if usecase_option == "Basic Chatbot":
            self.basic_chatbot_graph()
        if usecase_option == "Chatbot with Web":
            self.chatbot_with_tools_graph()

        return self.graphbuilder.compile()