
# Multi-Agent AI Intelligence Platform with RAG

## Project Overview
The Multi-Agent AI Intelligence Platform is an AI-powered research system that analyzes uploaded PDF documents, retrieves relevant information, generates answers, and prepares structured research reports.

It uses Retrieval-Augmented Generation (RAG) to provide answers grounded in uploaded documents.

## Key Features
- Multiple PDF document upload
- PDF text extraction and processing
- Text chunking and embedding generation
- Semantic search using ChromaDB
- Cross-Encoder document reranking
- Relevance-based result filtering
- AI answer generation using FLAN-T5
- Source page references
- Automated research reports
- Streamlit user interface
- FastAPI backend

## Technologies Used
- Python
- FastAPI
- Streamlit
- LangChain
- LangGraph
- ChromaDB
- Sentence Transformers
- Hugging Face Transformers
- PyPDF

## System Workflow

1. User uploads PDF documents.
2. Text is extracted from the PDFs.
3. Extracted text is divided into chunks.
4. Embeddings are generated.
5. Chunks are stored in ChromaDB.
6. User submits a research question.
7. Relevant chunks are retrieved.
8. Cross-Encoder reranks the retrieved results.
9. FLAN-T5 generates an answer using the retrieved context.
10. The system creates a structured research report.

## Project Structure

```text
multi-agent-intelligence/
│
├── agents/
│   ├── frontend.py
│   ├── research_agent.py
│   ├── analysis_agent.py
│   ├── planning_agent.py
│   ├── report_agent.py
│   └── orchestrator.py
│
├── app/
│   └── api.py
│
├── rag/
│   ├── chunker.py
│   ├── embedder.py
│   ├── vector_store.py
│   └── answer_generator.py
│
├── data/
├── reports/
├── chroma_db/
├── main.py
├── requirements.txt
└── README.md
```

## How to Run

### 1. Activate virtual environment

```bash
.\.venv312\Scripts\Activate.ps1
```

### 2. Start FastAPI

```bash
python -m uvicorn app.api:app --reload
```

API documentation:
http://127.0.0.1:8000/docs

### 3. Start Streamlit in another terminal

```bash
python -m streamlit run agents/frontend.py
```

Application:
http://localhost:8501

## Expected Output
The system generates:
- AI-generated answers
- Retrieved research findings
- Source document and page details
- Research analysis
- Prioritized action plans
- Downloadable research reports

## Future Enhancements
- Advanced multi-agent collaboration
- Improved semantic duplicate detection
- Document classification
- Research analytics dashboard
- Cloud deployment

## Conclusion
This project demonstrates how Retrieval-Augmented Generation, semantic search, document reranking, and AI agents can be combined to build an intelligent document-based research assistant.
