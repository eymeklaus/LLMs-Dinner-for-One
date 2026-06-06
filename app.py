import streamlit as st
from llm import get_chat_response
from state import init_state

st.title("🍽️ Dinner for One")
st.caption("Tell me what ingredients you have, and I'll help you create a delicious meal.")

init_state()

for msg in st.session_state.messages[1:]:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("What ingredients do you have available?"):

    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    reply = get_chat_response(st.session_state.messages)

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
    