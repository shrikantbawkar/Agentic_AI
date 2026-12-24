import streamlit as st
from langgraphagenticai.ui.streamlitui import loadui, display_result
from langgraphagenticai.LLMs.groqllm import GroqLLM
from langgraphagenticai.graph.graph_builder import Graph_builder


def loadAgenticAIUI():
    """
    Load and run the Agentic AI UI using Streamlit.
    This function initializes the Streamlit UI for the Agentic AI application. 
    It sets up the page configuration, loads user controls from the configuration file, 
    and displays the UI components based on user selections.
    """
    # Load the UI components
    ui_loader = loadui.LoadStreamlitUI()
    user_controls = ui_loader.load_ui()

    if not user_controls:
        st.error("Failed to load user controls. Please check the configuration file.")
        return

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    for message in st.session_state.chat_history:
        role = "assistant" if message.type == "ai" else "user"
        with st.chat_message(role):
            st.write(message.content)

    user_message = st.chat_input("Enter your message:")

    if user_message:
        try:
            obj_llm = GroqLLM(user_controls_input=user_controls)
            llm_model = obj_llm.get_llm_model()

            if not llm_model:
                st.error("Failed to initialize the LLM model. Please check your API key and model selection.")
                return

            usecase_option = user_controls.get("usecase_option")
            if not usecase_option:
                st.error("Use case option not selected. Please select a use case to proceed.")
                return

            # Build the chatbot graph based on the selected use case
            graph_builder_instance = Graph_builder(model=llm_model)
            try:
                graph = graph_builder_instance.setup_graph(usecase_option=usecase_option)
                display_result.DisplayResultStreamlit(usecase=usecase_option, graph=graph, user_message=user_message).display_result_on_ui()
            except Exception as e:
                st.error(f"Error setting up chatbot graph: {e}")
                return

        except Exception as e:
            st.error(f"Error initializing LLM model: {e}")
            return