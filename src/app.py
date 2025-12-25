from .query import query
from .generate import generate

question = input("Hi,please type your question here")

retrieved_chunks = query(question,20)
answer = generate(question,retrieved_chunks)
source_consolidation =[]
for chunk in retrieved_chunks:
    source_consolidation.append(chunk["source_name"])
print("\nAnswer:\n", answer)
print("\nSources:")
for src in source_consolidation:
    print("-", src)

