from app.config.model_loader import judge_llm


def evaluate_answer(question, answer, context):

    prompt = f"""
You are evaluating an AI answer.

Question: {question}

Answer: {answer}

Context: {context}

Score the answer from 1 to 10 using this scale:

1-3 → incorrect or hallucinated
4-6 → partially correct or missing details
7-8 → correct but not very detailed
9-10 → fully correct and well supported by context

Return ONLY the number.
"""

    result = judge_llm.invoke(prompt)

    try:
        score = int(result.content.strip())
    except:
        score = 5

    return score