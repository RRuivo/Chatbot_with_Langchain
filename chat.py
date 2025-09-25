import streamlit as st
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from model_openai import chain_memory

def open_chat(prompt, chain):
    if "messages" in st.session_state:
        messages = st.session_state["messages"]
    else:
        messages = []
        st.session_state["messages"] = messages
    
    if prompt:
        messages.append(HumanMessage(prompt))
        answer_ai = chain.invoke({"history": messages})
        messages.append(answer_ai)

        for message in messages:
            if message.type != "system":
                with st.chat_message(message.type):
                    st.write(message.content)


def my_app():
    st.header("The new Ruivo best Python chatbot", divider=True)
    st.markdown("#### Clear your doubts about Python here: ")
    prompt = st.chat_input("Digite your prompt here: ")
    open_chat(prompt, chain_memory)


if __name__ == "__main__":
    my_app()