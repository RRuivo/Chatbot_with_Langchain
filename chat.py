import streamlit as st
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from model_openai import chai

def open_chat(prompt):
    if prompt:
        messages = [HumanMessage(prompt)]

        for message in messages:
            if message.type != "system":
                with st.chat_message(message.type):
                    st.write(message.content)


def my_app():
    st.header("The new Ruivo best Python chatbot", divider=True)
    st.markdown("#### CLear your doubts about Python here: ")
    prompt = st.chat_input("Digite your prompt here: ")
    open_chat(prompt)


if __name__ == "__main__":
    my_app()