from langchain_tavily import TavilySearch
from langgraph.prebuilt import ToolNode

def get_tools():
    """
    This function will return the available tools tobe used
    """

    tools=[TavilySearch(max_results=2)]
    return tools

def create_tool_node(tools):
    """
    create and return the tool node for the graph
    """

    return ToolNode(tools=tools)
