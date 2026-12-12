from dotenv import load_dotenv
load_dotenv()
from langgraph.checkpoint.memory import MemorySaver
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
import streamlit as st
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent


llm = ChatGroq(model="openai/gpt-oss-120b", streaming=True)


st.title("QnA Chatbot")
st.markdown("This is a simple QnA chatbot with Google Search capabilities.")

query = st.chat_input("Ask anything...")


search = GoogleSerperAPIWrapper()
tool = [search.run]
if "memory" not in st.session_state:
    st.session_state.memory = MemorySaver()
    st.session_state.history=[]

for message in st.session_state.history:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)

agents = create_agent(
    model=llm,
    tools = tool,
    checkpointer = st.session_state.memory,
    system_prompt = "You are a AI agent that can search on google as well"
)



if query:
    st.chat_message("user").markdown(query)
    st.session_state.history.append({"role":"user","content":query})
    res = agents.stream({"messages":[{"role":"user","content":query}]},
                        {"configurable":{"thread_id":"1"}},
                        stream_mode="messages"
                        )

    ai_container = st.chat_message("ai")
    with ai_container:
        space = st.empty()
        message = ""
        for chunk in res:
            message = message + chunk[0].content
            space.write(message)

    st.session_state.history.append({"role":"ai","content":message})

