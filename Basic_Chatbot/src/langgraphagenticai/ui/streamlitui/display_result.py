import streamlit as st
from langchain_core.messages import HumanMessage


class DisplayResultStreamlit:
    def __init__(self,usecase,graph,user_message):
        self.usecase= usecase
        self.graph = graph
        self.user_message = user_message

    def display_result_on_ui(self):
        usecase= self.usecase
        graph = self.graph
        user_message = self.user_message
        if usecase =="Basic Chatbot":
            history = st.session_state.chat_history
            human_message = HumanMessage(content=user_message)
            result = graph.invoke({"messages": [*history, human_message]})
            assistant_message = result["messages"][-1]
            history.extend((human_message, assistant_message))

            with st.chat_message("user"):
                st.write(user_message)
            with st.chat_message("assistant"):
                st.write(assistant_message.content)