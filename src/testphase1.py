# src/testphase1.py
import sys
import os
sys.path.append(os.path.dirname(__file__))

from extract import extract_text_from_pdf
from chunk import make_chunks
from embed import embedding_vector_list

# --- 1. Test inputs ---
pdf_path = "data/pdfs/test.txt"  # Replace with an actual small PDF for testing
chunk_size = 500              # number of characters per chunk
overlap = 100                 # overlap between chunks

# --- 2. Extract text from PDF ---
texts = extract_text_from_pdf(pdf_path)
print(f"Extracted text length: {len(texts)} characters")

# --- 3. Chunk the text ---
chunked_list = make_chunks(texts, chunk_size, overlap)
print(f"Number of chunks: {len(chunked_list)}")

# Optional: show first chunk preview
print("First chunk preview:", chunked_list[0][:200], "...")

# --- 4. Generate embeddings ---
vectors = embedding_vector_list(chunked_list)
print(f"Total embeddings: {len(vectors)}")
print(f"Shape of first embedding vector: {vectors[0].shape}")

print("\n✅ Test completed successfully!")


