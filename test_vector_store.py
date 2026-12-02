from rag.document_loader import load_pdf
from rag.chunker import chunk_text
from rag.embedder import create_embeddings
from rag.vector_store import store_chunks, search_chunks

documents = load_pdf("data/Cloud_Computing_Unit_1_Complete_Notes.pdf")

all_text = ""

for doc in documents:
    all_text += doc["text"] + "\n"

chunks = chunk_text(all_text)

embeddings = create_embeddings(chunks)

store_chunks(chunks, embeddings)

query = "What is cloud computing?"

query_embedding = create_embeddings([query])[0]

results = search_chunks(query_embedding)

print("\nRelevant Content:\n")

for text in results["documents"][0]:
    print(text)
    print("-" * 50)