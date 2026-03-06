from app.config.model_loader import generator_llm


def generate_answer(question, context):

    prompt = f"""
You are a helpful assistant.

Answer the question using ONLY the context below.

Context:
{context}

Question:
{question}

Answer clearly.
"""

    response = generator_llm.invoke(prompt)

    return response.content