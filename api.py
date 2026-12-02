
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel, Field
from io import BytesIO
from pypdf import PdfReader

from agents.orchestrator import run_workflow
from rag.chunker import chunk_pages
from rag.embedder import create_embeddings
from rag.vector_store import store_chunks, collection


app = FastAPI(
    title="Multi-Agent AI Intelligence Platform",
    description="PDF-based AI Research and Intelligence System"
)


class QuestionRequest(BaseModel):
    question: str = Field(min_length=1)


@app.get("/")
def home():
    return {
        "message": "AI Intelligence Platform is running!"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):

    try:
        report = run_workflow(request.question.strip())
        return report

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating report: {str(error)}"
        )


@app.post("/upload")
async def upload_pdfs(files: list[UploadFile] = File(...)):

    if not files:
        raise HTTPException(
            status_code=400,
            detail="Please upload at least one PDF file."
        )

    all_chunks = []
    all_metadata = []
    uploaded_names = []
    skipped_files = []

    # Read and validate uploaded files
    for file in files:

        filename = file.filename or "Unknown file"

        if not filename.lower().endswith(".pdf"):
            skipped_files.append({
                "filename": filename,
                "reason": "Only PDF files are supported."
            })
            continue

        try:
            pdf_bytes = await file.read()

            if not pdf_bytes:
                skipped_files.append({
                    "filename": filename,
                    "reason": "File is empty."
                })
                continue

            reader = PdfReader(BytesIO(pdf_bytes))

            if reader.is_encrypted:
                try:
                    reader.decrypt("")
                except Exception:
                    skipped_files.append({
                        "filename": filename,
                        "reason": "Password-protected PDF."
                    })
                    continue

            pages = []

            for page_number, page in enumerate(
                reader.pages, start=1
            ):

                text = page.extract_text() or ""

                if text.strip():
                    pages.append({
                        "page": page_number,
                        "text": text
                    })

            if not pages:
                skipped_files.append({
                    "filename": filename,
                    "reason": "No readable text found in PDF."
                })
                continue

            chunks, metadata = chunk_pages(pages)

            for item in metadata:
                item["source"] = filename

            all_chunks.extend(chunks)
            all_metadata.extend(metadata)
            uploaded_names.append(filename)

        except Exception as error:
            skipped_files.append({
                "filename": filename,
                "reason": str(error)
            })

        finally:
            await file.close()

    # Stop if no valid PDF content was found
    if not all_chunks:
        return {
            "message": "No valid PDF content found.",
            "files_uploaded": 0,
            "skipped_files": skipped_files
        }

    try:
        # Create embeddings
        embeddings = create_embeddings(all_chunks)

        # Clear previous indexed documents
        existing = collection.get()

        if existing["ids"]:
            collection.delete(ids=existing["ids"])

        # Store new documents
        store_chunks(
            all_chunks,
            embeddings,
            all_metadata
        )

        return {
            "message": "PDF documents indexed successfully!",
            "files_uploaded": len(uploaded_names),
            "filenames": uploaded_names,
            "chunks_created": len(all_chunks),
            "skipped_files": skipped_files
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"PDF indexing failed: {str(error)}"
        )
