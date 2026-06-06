import streamlit as st
from prompts import SYSTEM_PROMPT

def init_state():
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "assistant",
                "content": "Hello! I'm your personal chef assistant. What would you like to eat today?"
            }
        ]