import os
import streamlit as st
from dotenv import load_dotenv
from assitants.prompts import SPECIALTIES, prompt_build
from services.openai_chat import streamer_chat
from utils.session import get_history, add_message, clear_history

load_dotenv()

st.set_page_config(page_title="Asistente Estudiantil", page_icon="🤖📚")

with st.sidebar:
    st.title("Configuracion")
    topic = st.selectbox("Especialidad", list(SPECIALTIES.keys()))
    temperature = st.slider("Creatividad", 0.0, 1.0, 0.2, 0.1)
    model=st.text_input("Model", os.getenv("OPENAI_MODEL", "gpt-5o"))
    if st.button("Limpiar Chat"):
        clear_history()
        st.rerun()

st.title("Asistente Estudiantil 🤖📖")

history = get_history()
if not any(m["role"]=="system" for m in history):
    add_message("system", prompt_build(topic))

for msg in history:
    if msg["role"] in ("user", "assistant"):
        with st.chat_message(msg["role"]):
            st.markdown(msh["content"])

user= st.chat_input("Tienes alguna duda?...")
if user:
    add_message("user", user)
    with st.chat_message("user"):
        st.markdown(user)
    
    with st.chat_message("assistant"):
        placeholder = st.empty()
        text=""
        for c in streamer_chat(model, temperature):
            text += c
            placeholder.markdown(text)
        add_message("assistant", text)

