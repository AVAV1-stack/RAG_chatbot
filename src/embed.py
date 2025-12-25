
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-mpnet-base-v2")

def embedding_vector_list(chunked_list):
    vector_list = model.encode(chunked_list, convert_to_numpy=True)
    return vector_list



