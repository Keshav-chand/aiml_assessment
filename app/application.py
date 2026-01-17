import streamlit as st
from dotenv import load_dotenv

from app.components.qa_engine import generate_answer

load_dotenv()

st.set_page_config(page_title="Document QA (RAG)", layout="wide")

st.title("📄 Document Question Answering System")
st.caption("Answers are generated strictly from retrieved document chunks.")

query = st.text_input(
    "Ask a question about the document:",
    placeholder="e.g. What is the outlook for Qatar’s economy in the medium term?"
)

if st.button("Get Answer"):
    if not query.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Retrieving relevant context and generating answer..."):
            result = generate_answer(query)

        st.markdown("###  Question")
        st.write(query)

        st.markdown("###  Answer")
        st.write(result["answer"])

        st.markdown("###  Supporting Evidence")
        for idx, chunk in enumerate(result["evidence"], start=1):
            with st.expander(f"Evidence {idx} (Page {chunk['page']})"):
                st.write(chunk["content"])
