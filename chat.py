import streamlit as st
from model_openai import chain_memory, chats

def open_chat(prompt, chain_memory, chats):
    area = st.selectbox("Choose what Python area your doubt?", options=["Data", "Sites", "Automations"])
    config = {"configurable": {"session_id":area}}
    
    if prompt:
        chain_memory.invoke({"message": prompt}, config=config)

    if area in chats:
        for message in chats[area].messages:
            if message.type != "system":
                with st.chat_message(message.type):
                    st.write(message.content)


def my_app():
    st.header("The new Ruivo best Python chatbot", divider=True)
    st.markdown("#### Clear your doubts about Python here: ")
    prompt = st.chat_input("Digite your prompt here: ")
    open_chat(prompt, chain_memory, chats)


if __name__ == "__main__":
    my_app()