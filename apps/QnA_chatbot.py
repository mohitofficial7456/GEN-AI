from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import streamlit as st

load_dotenv()

llm = ChatOpenAI(model="gpt-5.2")

st.title("QnA Chatbot")
st.markdown("This is a simple QnA chatbot built using LangChain and OpenAI's GPT-5.2 model.")

if "messages" not in st.session_state:
    st.session_state.messages = []

query = st.chat_input("Ask a question...")

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)

if query:
    st.session_state.messages.append({"role":"user","content":query})
    st.chat_message("user").markdown(query)
    res = llm.invoke(st.session_state.messages)
    st.session_state.messages.append({"role":"ai","content":res.content})
    st.chat_message("ai").markdown(res.content)
