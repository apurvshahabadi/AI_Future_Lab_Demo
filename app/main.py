from app.pipeline.self_improving_loop import run_agent

if __name__ == "__main__":

    while True:

        question = input("Ask a question: ")

        result = run_agent(question)

        print("\nAnswer:\n", result["answer"])
        print("\nConfidence:", result["confidence"])