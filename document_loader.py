from pathlib import Path
from pypdf import PdfReader


def load_pdf(file_path: str):
    reader = PdfReader(file_path)
    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            documents.append({
                "page": page_number,
                "text": text
            })

    return documents