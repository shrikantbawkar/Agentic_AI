import streamlit as st
import os

from langgraphagenticai.ui.uniconfigfile import Config

class LoadStreamlitUI:
    def __init__(self):
        self.config = Config()
        self.user_controls = {}

    def load_ui(self):
        page_title = self.config.get("PAGE_TITLE")[0]
        st.set_page_config(page_title=page_title)
        st.title(page_title)
        st.header(page_title)

        with st.sidebar:
            # Load LLM options from config file
            llm_options = self.config.get("LLM_OPTION")
            self.user_controls["llm_option"] = st.selectbox("Select LLM Option:", llm_options)

            # Load Groq Model options from config file
            if self.user_controls["llm_option"] == "groq":
                groq_model_options = self.config.get("GROC_MODEL_OPTION")
                self.user_controls["groq_model_option"] = st.selectbox("Select Groq Model Option:", groq_model_options)
                self.user_controls["GROQ_API_KEY"] = st.session_state["GROQ_API_KEY"] = st.text_input("API Key", type="password", key="api_key")

                if not self.user_controls["GROQ_API_KEY"]:
                    st.warning("Please enter your API key to proceed. Dont have one? Get it from https://groq.com/llm")

            # Load Use Case options from config file
            usecase_options = self.config.get("USECASE_OPTION")
            self.user_controls["usecase_option"] = st.selectbox("Select Use Case Option:", usecase_options)

            
            # Load Groq Model options from config file
            if self.user_controls["usecase_option"] == "Chatbot with Web":
                os.environ["TAVILY_API_KEY"] = self.user_controls["TAVILY_API_KEY"] = st.session_state["TAVILY_API_KEY"] = st.text_input("Tavily API Key", type="password", key="tavily_api_key")

                if not self.user_controls["TAVILY_API_KEY"]:
                    st.warning("Please enter your Tavily API key to proceed. Dont have one? Get it from https://www.tavily.com/")
            
        return self.user_controls