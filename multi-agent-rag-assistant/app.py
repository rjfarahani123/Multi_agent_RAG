import streamlit as st
from src.pipeline import MultiAgentRAGPipeline

st.set_page_config(page_title="Multi-Agent Legal RAG Assistant", layout="wide")

st.title("Multi-Agent Legal Research Assistant")
st.caption("RAG + hybrid retrieval + multi-agent orchestration — no FAISS required")

@st.cache_resource
def load_pipeline():
    return MultiAgentRAGPipeline()

pipeline = load_pipeline()

query = st.text_area(
    "Ask a legal research question",
    value="What is the standard for summary judgment?",
    height=100
)

if st.button("Run Multi-Agent RAG"):
    result = pipeline.answer(query)

    st.subheader("Final Answer")
    st.write(result["answer"])

    st.subheader("Grounded Analysis")
    for item in result["analysis"]:
        with st.expander(item["source"]):
            st.write(item["point"])

    st.subheader("Citations / Retrieval Scores")
    st.dataframe(result["citations"])

    st.subheader("Reliability Notes")
    for note in result["reliability_notes"]:
        st.write(f"- {note}")
