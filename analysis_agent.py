
def analysis_agent(research_data):
    analysis = []
    seen = set()

    for item in research_data:
        text = item["text"].replace("\n", " ").strip()
        page = item["page"]
        filename = item["filename"]

        sentences = text.split(". ")

        for sentence in sentences:
            sentence = " ".join(sentence.split()).strip()

            if len(sentence) > 40:
                key = sentence.lower().rstrip(".")

                if key not in seen:
                    seen.add(key)

                    analysis.append(
                        f"{sentence} (Source: {filename}, Page {page})"
                    )

    return analysis[:10]
