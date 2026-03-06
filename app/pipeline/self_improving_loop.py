from app.rag.rag_pipeline import retrieve_documents
from app.agents.generator_agent import generate_answer
from app.agents.judge_agent import evaluate_answer


def run_agent(question):

    context, docs = retrieve_documents(question)

    # If no meaningful context found
    if context.strip() == "":
        return {
            "answer": "I could not find relevant information in the knowledge base.",
            "confidence": 0,
            "context": []
        }

    answer = generate_answer(question, context)

    score = evaluate_answer(question, answer, context)

    # Reflection loop
    if score < 6:

        context, docs = retrieve_documents(question, k=5)

        answer = generate_answer(question, context)

        score = evaluate_answer(question, answer, context)

    return {
        "answer": answer,
        "confidence": score,
        "context": [doc.page_content for doc in docs]
    }