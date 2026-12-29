import os
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

st.set_page_config(page_title="MEGSYRA AI Workflow", page_icon="■")
st.title("MEGSYRA AI Workflow Assistant")
st.caption("A simple UI/API-style workflow for question answering and summarization.")

if not os.getenv("OPENAI_API_KEY"):
    st.error("Configure OPENAI_API_KEY in your local .env file.")
    st.stop()

client = OpenAI()

mode = st.selectbox("Choose a task", ["Question answering", "Summarization"])
source_text = st.text_area(
    "Enter your question or paste document text",
    height=180,
    placeholder="Type a question or paste text here...",
)


def ask_model(task, text):
    if task == "Summarization":
        instruction = "Summarize the supplied text into key points. Do not add facts."
    else:
        instruction = "Answer the question clearly. State when information is missing."
    result = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        temperature=0.2,
        messages=[
            {"role": "system", "content": instruction},
            {"role": "user", "content": text},
        ],
    )
    return result.choices[0].message.content or ""


if st.button("Run AI task", type="primary"):
    if len(source_text.strip()) < 3:
        st.warning("Please enter at least three characters.")
    else:
        with st.spinner("Processing..."):
            try:
                st.session_state["last_result"] = ask_model(mode, source_text)
            except Exception:
                st.error("The AI service could not complete the request.")

if "last_result" in st.session_state:
    st.subheader("Result")
    st.write(st.session_state["last_result"])

st.divider()
st.caption("Review AI output before using it in formal decisions or submissions.")
