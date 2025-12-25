from src.query import query
from .eval_questions import EVAL_QUESTIONS

K = 5

def test_retrieval():
    for item in EVAL_QUESTIONS:
        question = item["question"]
        expected_sources = set(item["expected_sources"])

        chunks = query(question, K)
        retrieved_sources = set(
            chunk["source_name"] for chunk in chunks
        )

        hit = expected_sources.intersection(retrieved_sources)

        print("\nQUESTION:", question)
        print("Expected sources:", expected_sources)
        print("Retrieved sources:", retrieved_sources)
        print("PASS:", bool(hit))

if __name__ == "__main__":
    test_retrieval()
