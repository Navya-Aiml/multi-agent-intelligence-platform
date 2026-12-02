
import chromadb
import uuid

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(
    name="research_docs"
)


def store_chunks(chunks, embeddings, metadata=None):
    if not chunks:
        print("No chunks to store.")
        return

    ids = [str(uuid.uuid4()) for _ in chunks]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadata if metadata else [
            {"page": 0} for _ in chunks
        ]
    )

    print("Chunks stored successfully!")


def search_chunks(query_embedding, top_k=8):

    total_chunks = collection.count()

    if total_chunks == 0:
        return {
            "documents": [[]],
            "metadatas": [[]],
            "distances": [[]]
        }

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=min(top_k, total_chunks),
        include=["documents", "metadatas", "distances"]
    )

    if not results["documents"] or not results["documents"][0]:
        return {
            "documents": [[]],
            "metadatas": [[]],
            "distances": [[]]
        }

    return results
