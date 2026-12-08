
import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login
from app_model.ai import ask_ai

st.set_page_config(
    page_title="COVID-19 AI Assistant",
    layout="wide"
)

require_login()

st.title("COVID-19 AI Assistant")
st.caption("Ask questions about the historical COVID-19 dataset.")

try:
    api_key = st.secrets.get("AI_API_KEY")
except FileNotFoundError:
    api_key = None

if not api_key:
    st.warning("No API key set. The AI feature is unavailable.")
    st.stop()

conn = connect_database()
df = get_all_records(conn)
conn.close()

st.write("Total database records:", len(df))

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask about COVID-19 data")

if prompt:
    st.chat_message("user").write(prompt)

    with st.spinner("Thinking..."):
        reply = ask_ai(
            question=prompt,
            df=df,
            api_key=api_key,
            history=st.session_state.messages
        )

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    st.chat_message("assistant").write(reply)
