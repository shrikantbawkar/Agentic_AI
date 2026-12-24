import streamlit as st
from langchain_core.messages import HumanMessage


class DisplayResultStreamlit:
    SUPPORTED_USECASES = {"Basic Chatbot", "Chatbot with Web"}

    def __init__(self, usecase, graph, user_message):
        self.usecase = usecase
        self.graph = graph
        self.user_message = user_message

    def display_result_on_ui(self):
        if self.usecase not in self.SUPPORTED_USECASES:
            raise ValueError(f"Unsupported use case: {self.usecase}")

        history = st.session_state.chat_history
        human_message = HumanMessage(content=self.user_message)
        result = self.graph.invoke({"messages": [*history, human_message]})
        assistant_message = result["messages"][-1]
        history.extend((human_message, assistant_message))

        with st.chat_message("user"):
            st.write(self.user_message)
        with st.chat_message("assistant"):
            st.write(assistant_message.content)