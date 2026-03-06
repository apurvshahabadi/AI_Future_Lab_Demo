import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from app.pipeline.self_improving_loop import run_agent


st.set_page_config(page_title="Agentic RAG Demo", layout="wide")

st.title("Agentic RAG Demo – Autonomous Vehicles")

st.markdown(
"""
This system retrieves information from a **PDF knowledge base**, generates an answer,
and then uses a **judge model** to evaluate the response quality.
"""
)

question = st.text_input("Ask a question about autonomous vehicles")

if st.button("Submit"):

    result = run_agent(question)

    st.divider()

    # FINAL ANSWER
    st.subheader("Final Answer")

    st.success(result["answer"])

    st.divider()

    # JUDGE SCORE
    st.subheader("Judge Confidence Score")

    score = result["confidence"]

    col1, col2 = st.columns([1, 3])

    with col1:
        st.metric("Score", score)

    with col2:
        st.progress(score / 10)

    st.divider()

    # RETRIEVED CHUNKS
    st.subheader("Retrieved Document Chunks")

    if len(result["context"]) == 0:
        st.warning("No relevant information found in the knowledge base.")
    else:

        for i, doc in enumerate(result["context"]):

            with st.expander(f"Chunk {i+1}"):

                st.write(doc)