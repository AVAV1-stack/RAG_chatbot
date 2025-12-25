from src.query import query
from src.generate import generate

question = input("Ask a question: ")

chunks = query(question, 5)
answer, sources = generate(question, chunks)

print("\nAnswer:")
print(answer)

print("\nSources:")
for s in sources:
    print("-", s)
