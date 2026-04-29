from typing import List, Dict


class RetrieverAgent:
    """Agent responsible for finding relevant legal context."""

    def __init__(self, retriever):
        self.retriever = retriever

    def run(self, query: str) -> List[Dict]:
        return self.retriever.retrieve(query, k=3)


class SummarizerAgent:
    """Agent responsible for summarizing retrieved legal context."""

    def run(self, query: str, retrieved_chunks: List[Dict]) -> Dict:
        key_points = []
        for chunk in retrieved_chunks:
            key_points.append({
                "source": chunk["citation"],
                "point": chunk["text"]
            })

        return {
            "query": query,
            "summary": (
                "The retrieved legal materials suggest that the answer depends on the applicable doctrine, "
                "the procedural posture, and the specific facts. The most relevant authorities are summarized below."
            ),
            "key_points": key_points
        }


class ReasoningAgent:
    """Coordinator agent that combines retrieval and summarization into a final structured answer."""

    def run(self, query: str, retrieved_chunks: List[Dict], summary: Dict) -> Dict:
        citations = [
            {
                "citation": chunk["citation"],
                "relevance_score": round(chunk["score"], 3)
            }
            for chunk in retrieved_chunks
        ]

        return {
            "question": query,
            "answer": summary["summary"],
            "analysis": summary["key_points"],
            "citations": citations,
            "reliability_notes": [
                "Answer is grounded only in retrieved sample documents.",
                "For production legal use, add jurisdiction/date filters, citation validation, and human review.",
                "Hybrid retrieval combines semantic similarity and keyword relevance."
            ]
        }
