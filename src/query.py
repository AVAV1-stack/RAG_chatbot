
from .embed import embedding_vector_list
import faiss
import pickle

def query(query_string,k):

    index = faiss.read_index("index.faiss")
    with open("metadata.pkl","rb") as f:
        metadata_list = pickle.load(f)

  
   
    query_vector = embedding_vector_list([query_string]).astype('float32')

    distances,indices = index.search(query_vector,k)
    chunk_list = []
    for rank,idx in enumerate(indices[0]):
        chunk_list.append({
            "chunk_text": metadata_list[idx]["chunk_text"],
            "distance" : distances[0][rank],
            "source_name": metadata_list[idx]["source"]

            })
    


    return chunk_list

       

   
   