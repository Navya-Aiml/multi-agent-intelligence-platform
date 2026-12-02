
from sentence_transformers import SentenceTransformer, CrossEncoder


# Model for creating embeddings
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# Reranking model loads only when needed
reranker = None


def create_embeddings(texts):
    embeddings = embedding_model.encode(texts)
    return embeddings


def rerank_documents(question, documents):
    global reranker

    if not documents:
        return []

    if reranker is None:
        reranker = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2"
        )

    pairs = [
        (question, document)
        for document in documents
    ]

    scores = reranker.predict(pairs)

    ranked_results = sorted(
        zip(documents, scores),
        key=lambda item: float(item[1]),
        reverse=True
    )

    return ranked_results
