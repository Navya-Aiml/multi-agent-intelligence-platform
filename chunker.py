def chunk_text(text, chunk_size=1000, overlap=150):
    chunks = []
    paragraphs = text.split("\n")

    current_chunk = ""

    for paragraph in paragraphs:
        paragraph = paragraph.strip()

        if not paragraph:
            continue

        if len(current_chunk) + len(paragraph) <= chunk_size:
            current_chunk += paragraph + "\n"
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())

            current_chunk = paragraph + "\n"

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks


def chunk_pages(pages, chunk_size=1000):
    chunks = []
    metadata = []

    for page in pages:
        text = page["text"]
        page_number = page["page"]

        page_chunks = chunk_text(text, chunk_size=chunk_size, overlap=0)

        for chunk in page_chunks:
            chunks.append(chunk)
            metadata.append({"page": page_number})

    return chunks, metadata