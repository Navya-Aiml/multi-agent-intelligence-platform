from rag.chunker import chunk_text
from rag.document_loader import load_pdf
from rag.embedder import create_embeddings

documents = load_pdf("data/Cloud_Computing_Unit_1_Complete_Notes.pdf")

all_text = ""

for doc in documents:
    all_text += doc["text"] + "\n"

chunks = chunk_text(all_text)

embeddings = create_embeddings(chunks)

print("Total chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)
print("First embedding:", embeddings[0][:10])