
import re

from rag.embedder import create_embeddings, rerank_documents
from rag.vector_store import search_chunks


STOP_WORDS = {
    "what", "is", "are", "the", "a", "an",
    "of", "in", "on", "to", "and", "for",
    "explain", "describe", "about", "how"
}


def get_keywords(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    return {
        word for word in words
        if word not in STOP_WORDS and len(word) > 2
    }


def research_agent(question):

    query_embedding = create_embeddings([question])[0]

    results = search_chunks(query_embedding, top_k=8)

    research_data = results["documents"][0]
    metadata = results["metadatas"][0]
    distances = results["distances"][0]

    query_keywords = get_keywords(question)

    research_with_sources = []
    seen = set()

    overview_terms = [
        "CONTENTS",
        "TEXTBOOK COVERAGE",
        "MAJOR TOPICS",
        "DETAILED TEXTBOOK-BASED STUDY NOTES",
        "11 MAJOR TOPICS"
    ]

    # Step 1: Initial filtering and relevance calculation
    for text, meta, distance in zip(
        research_data, metadata, distances
    ):

        key = text.strip().lower()

        if key in seen:
            continue

        seen.add(key)

        distance = float(distance)

        if distance >= 1.2:
            continue

        content_keywords = get_keywords(text)

        matched = query_keywords.intersection(
            content_keywords
        )

        keyword_score = (
            len(matched) / len(query_keywords)
            if query_keywords else 0
        )

        semantic_score = max(
            0, 1 - distance / 2
        )

        final_score = (
            0.65 * semantic_score
            + 0.35 * keyword_score
        )

        upper_text = text.upper()

        if any(
            term in upper_text
            for term in overview_terms
        ):
            continue

        if query_keywords and keyword_score == 0:
            continue

        research_with_sources.append({
            "text": text,
            "page": meta.get("page", 0),
            "filename": meta.get(
                "source",
                meta.get("filename", "Unknown PDF")
            ),
            "distance": distance,
            "relevance": round(
                final_score * 100, 2
            )
        })

    if not research_with_sources:
        return []

    # Step 2: Cross-Encoder reranking
    ranked_results = rerank_documents(
        question,
        [
            item["text"]
            for item in research_with_sources
        ]
    )

    rerank_scores = {
        text: float(score)
        for text, score in ranked_results
    }

    for item in research_with_sources:

        item["rerank_score"] = rerank_scores.get(
            item["text"], 0.0
        )

    # Step 3: Sort by Cross-Encoder score
    research_with_sources.sort(
        key=lambda item: item["rerank_score"],
        reverse=True
    )

    # Step 4: Filter weak matches
    filtered_results = [
        item
        for item in research_with_sources
        if item["rerank_score"] >= 0
    ]

    # Step 5: Return top 5 relevant results
    return filtered_results[:5]
