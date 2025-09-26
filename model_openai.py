from langchain.prompts import ChatPromptTemplate
from langchain_openai.chat_models import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts.chat import MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory
from dotenv import load_dotenv

load_dotenv()

chats = {}
def take_session(session_id):
    if session_id not in chats:
        chats[session_id] = InMemoryChatMessageHistory()
    return chats[session_id]

template_chat = ChatPromptTemplate(
    [
        ("system", "Responda o usuário com respostas diretas e o mais curtas possíveis, mas sempre respondendo a dúvida dele. As dúvidas são referentes a programação em {topic}. Qualquer outra dúvida que não seja desse tema apenas responda: não sou especialista no tema"),
        ("placeholder", "{history}"),
        ("user", "{message}")
    ], partial_variables={"topic": "Python"}
)

model = ChatOpenAI()

chain = template_chat | model
chain_memory = RunnableWithMessageHistory(chain,
                                          get_session_history= take_session,
                                          input_messages_key="message",
                                          history_messages_key="history")
