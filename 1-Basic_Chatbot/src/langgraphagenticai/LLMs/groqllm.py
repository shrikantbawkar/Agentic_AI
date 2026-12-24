import streamlit as st
import os
from langchain_groq import ChatGroq

class GroqLLM:
    def __init__(self, user_controls_input):
        self.user_controls_input = user_controls_input

    def get_llm_model(self):
        try:
            groq_api_key = self.user_controls_input["GROQ_API_KEY"]
            groq_model_option = self.user_controls_input["groq_model_option"]
            if groq_api_key == "" or groq_api_key is None or groq_model_option == "" or groq_model_option is None:
                st.error("Please enter your API key and select a Groq model option to proceed.")

            llm_model = ChatGroq(api_key=groq_api_key, model=groq_model_option)
        except Exception as e:
            raise ValueError(f"Error retrieving LLM model: {e}")

        return llm_model