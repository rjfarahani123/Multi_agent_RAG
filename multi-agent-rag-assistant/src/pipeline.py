from src.chunker import load_legal_docs
from src.retriever import HybridRetriever
from src.agents import RetrieverAgent, SummarizerAgent, ReasoningAgent


class MultiAgentRAGPipeline:
    """End-to-end multi-agent RAG pipeline."""

    def __init__(self, data_path: str = "data/sample_legal_docs.txt"):
        chunks = load_legal_docs(data_path)
        retriever = HybridRetriever(chunks)

        self.retriever_agent = RetrieverAgent(retriever)
        self.summarizer_agent = SummarizerAgent()
        self.reasoning_agent = ReasoningAgent()

    def answer(self, query: str):
        retrieved = self.retriever_agent.run(query)
        summary = self.summarizer_agent.run(query, retrieved)
        final = self.reasoning_agent.run(query, retrieved, summary)
        return final
