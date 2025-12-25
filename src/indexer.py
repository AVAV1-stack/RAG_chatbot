import faiss
from .embed import embedding_vector_list


def create_index(dimension):
   new_index = faiss.IndexFlatL2(dimension)
   return new_index




def add_vectors(index, vectors):
   vectors = vectors.astype('float32')
   index.add(vectors)




def save_index(index, path):
   faiss.write_index(index,path)
 


def load_index(path):
   index = faiss.read_index(path)
   return index