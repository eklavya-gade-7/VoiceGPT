import requests
import streamlit as st

BACKEND_URL = "http://localhost:8000/ask"

st.title("Voice Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "last_audio" not in st.session_state:
    st.session_state.last_audio = None

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

audio = st.audio_input("Click the mic to ask a question")

if audio is not None:
    audio_bytes = audio.getvalue()
    if audio_bytes != st.session_state.last_audio:
        st.session_state.last_audio = audio_bytes
        with st.spinner("Thinking..."):
            response = requests.post(
                BACKEND_URL,
                files={"file": ("audio.wav", audio_bytes, "audio/wav")},
            )
        data = response.json()
        st.session_state.messages.append({"role": "user", "content": data["question"]})
        st.session_state.messages.append({"role": "assistant", "content": data["answer"]})
        st.rerun()
