import streamlit as st

HISTORY_KEY="chat_history"

def get_history():
    if HISTORY_KEY not in st.session_state:
        st.session_state[HISTORY_KEY]=[]
    return st.session_state[HISTORY_KEY]

def add_message(role: str, content: str):
    st.session_state[HISTORY_KEY].append({"role": role, "content": content})

def clear_history():
    st.session_state[HISTORY_KEY]=[]
