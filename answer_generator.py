
from transformers import pipeline

generator = None


def generate_answer(question, context):

    global generator

    # Do not generate an answer without research data
    if not context or not context.strip():
        return (
            "No relevant information was found "
            "in the uploaded PDF documents. "
            "Please upload the correct study material "
            "or try another question."
        )

    # Load the model only when required
    if generator is None:
        generator = pipeline(
            "text2text-generation",
            model="google/flan-t5-small"
        )

    prompt = f"""
    Answer the question using only the given context.

    Do not add information from outside the context.
    If the answer is not available in the context,
    clearly say that the information is not available.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    result = generator(
        prompt,
        max_new_tokens=200,
        do_sample=False
    )

    answer = result[0]["generated_text"].strip()

    if not answer:
        return "Unable to generate an answer from the provided context."

    return answer
