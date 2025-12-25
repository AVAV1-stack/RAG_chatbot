from src.query import query
from src.generate import generate
from .eval_questions import EVAL_QUESTIONS

def test_generation():
    for item in EVAL_QUESTIONS:
        question = item["question"]

        chunks = query(question, 5)
        answer, sources = generate(question, chunks)

        print("\nQUESTION:", question)
        print("ANSWER:", answer)
        print("SOURCES:", sources)

if __name__ == "__main__":
    test_generation()
