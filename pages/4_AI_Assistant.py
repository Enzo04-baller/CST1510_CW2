from app_model.db import connect_database
from app_model.records import get_all_records

import streamlit as st
from groq import Groq

from app_model.session import require_login

st.set_page_config(page_title="COVID-19 AI Assistant", layout="wide")

require_login()

st.title("COVID-19 AI Assistant")
conn = connect_database()
df = get_all_records(conn)
conn.close()
st.write("Total database records:", len(df))

data_context = df.to_csv(index=False)

system_message = {
    "role": "system",
    "content": (
        "You are a COVID-19 data assistant. "
        "Answer questions using the dataset below. "
        f"The dataset contains exactly {len(df)} records. "
        "This is historical data, not live data. "
        "Do not invent statistics. "
        "Do not provide personal medical advice.\n\n"
        + data_context
    )
}

try:
    api_key = st.secrets.get("AI_API_KEY")
except FileNotFoundError:
    api_key = None

if not api_key:
    st.error("No API key set - the AI feature will be skipped, not crash.")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Enter your prompt here:")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    st.chat_message("user").write(prompt)

    client = Groq(api_key=api_key)

    with st.spinner("Thinking..."):
        completion = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[system_message] + st.session_state.messages,
        )

    reply = completion.choices[0].message.content

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    st.chat_message("assistant").write(reply)
