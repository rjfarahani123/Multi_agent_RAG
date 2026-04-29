# Multi-Agent Legal Research Assistant

A portfolio-ready **Multi-Agent Retrieval-Augmented Generation (RAG)** system designed for legal research workflows.

This project was built to demonstrate practical AI engineering skills for roles focused on:

- Multi-agent LLM systems
- Retrieval-Augmented Generation
- Hybrid retrieval
- Prompt / workflow design
- Tool-augmented reasoning
- Structured outputs
- Reliability and evaluation thinking

## Why this project matters

Legal research is a strong use case for RAG because users need answers that are:

- Grounded in source documents
- Citation-aware
- Reliable
- Easy to inspect
- Fast enough for real-world search workflows

This project simulates a legal research assistant that retrieves relevant legal passages, summarizes them, and produces a structured answer with citations and reliability notes.

## Architecture

The system uses a simple multi-agent design:

### 1. Retriever Agent

Finds relevant legal context using hybrid retrieval:

- Dense semantic retrieval using `sentence-transformers`
- Sparse keyword retrieval using BM25
- Weighted score fusion

This version intentionally avoids FAISS to keep installation simple on Mac and local environments.

### 2. Summarizer Agent

Summarizes retrieved legal chunks into key points.

### 3. Reasoning / Coordinator Agent

Combines retrieved evidence and summarized points into a final structured answer with citations and reliability notes.

## Tech Stack

- Python
- Streamlit
- sentence-transformers
- scikit-learn cosine similarity
- BM25 via rank-bm25
- NumPy / pandas

## Repo Structure

```text
multi-agent-rag-assistant-no-faiss/
├── app.py
├── requirements.txt
├── data/
│   └── sample_legal_docs.txt
└── src/
    ├── agents.py
    ├── chunker.py
    ├── pipeline.py
    └── retriever.py
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

On Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Example Questions

Try:

```text
What is the standard for summary judgment?
```

```text
How do courts evaluate contract ambiguity?
```

```text
What elements are needed for negligence?
```

```text
How should a legal research system handle citations?
```

## Example Output

```json
{
  "question": "What is the standard for summary judgment?",
  "answer": "The retrieved legal materials suggest...",
  "analysis": [
    {
      "source": "DOC 3: Summary Judgment",
      "point": "Summary judgment may be granted when..."
    }
  ],
  "citations": [
    {
      "citation": "DOC 3: Summary Judgment",
      "relevance_score": 0.82
    }
  ],
  "reliability_notes": [
    "Answer is grounded only in retrieved sample documents.",
    "For production legal use, add jurisdiction/date filters, citation validation, and human review.",
    "Hybrid retrieval combines semantic similarity and keyword relevance."
  ]
}
```

## Production Improvements

For a real legal research product, I would extend this system with:

- Citation-aware chunking
- Jurisdiction and court-level filters
- Date-aware retrieval
- Reranking using a cross-encoder
- Query rewriting
- Context-window optimization
- Source attribution validation
- Hallucination checks
- Human-in-the-loop review
- Latency and cost monitoring
- Automated evaluation using golden question-answer pairs

## Interview Talking Points

I built this project to show how I think about applied AI systems beyond a simple chatbot.

Key design choices:

1. **Hybrid retrieval**
   - Dense embeddings capture semantic similarity.
   - BM25 captures exact legal keywords.
   - Score fusion improves recall and precision.

2. **Multi-agent orchestration**
   - The retriever agent focuses on source discovery.
   - The summarizer agent extracts evidence.
   - The reasoning agent produces the final grounded answer.

3. **Reliability**
   - The answer includes citations and retrieval scores.
   - The system explicitly states reliability limitations.
   - A production version would add citation validation and evaluation datasets.

4. **Scalability**
   - FAISS, OpenSearch, Pinecone, Weaviate, or pgvector could replace the local similarity search.
   - The architecture is modular, so retrieval, reranking, and generation can be scaled independently.

## Resume Bullet

Built a multi-agent legal RAG assistant using hybrid retrieval, tool-augmented agent workflows, structured outputs, and citation-grounded responses; designed the system to demonstrate scalable retrieval, prompt orchestration, and reliability patterns for domain-specific AI applications.
