import pathlib
from src.extract import extract_text_from_pdf
from src.chunk import make_chunks
from src.embed import embedding_vector_list
import faiss
import numpy as np
import pickle
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

def run_pipeline(folder):
    directory_path = pathlib.Path(folder)
    list_files = list(directory_path.iterdir())
    print(f"Found {len(list_files)} files:", list_files)


    pdf_list = []


    for file in list_files :
        if file.suffix ==".pdf":
            file_dict={}
            file_dict["name"] = file.name
            file_dict["path"] = file
            pdf_list.append(file_dict)

    documents = []
    for i in pdf_list:
        new_dict = {}
        clean_text = extract_text_from_pdf(i["path"])
        new_dict["source"] = i["name"]
        new_dict["text"] = clean_text

        documents.append(new_dict)

    chunk_entry = []

    for i in documents:
        newer_dict = {}
        newer_dict["text"] = make_chunks(i["text"],CHUNK_SIZE,CHUNK_OVERLAP)
        print("Chunks:", len(newer_dict["text"]))
        print("First chunk preview:", newer_dict["text"][0][:200])
        newer_dict["source"] = i["source"]
        

        chunk_entry.append(newer_dict)


    final_index_entries = []
    for m in chunk_entry:
        chunks = m["text"]
        vectors = embedding_vector_list(chunks)
        print("Embedding shape:", len(vectors), len(vectors[0]))
        for idx, vector in enumerate(vectors):
            final_index_entries.append({
                "vector": vector,
                "metadata": {"source": m["source"], "chunk_count": idx,"chunk_text" : chunks[idx]}
            })
       
    
        
        
    
    
    vectors = np.array([entry["vector"]for entry in final_index_entries]).astype("float32")
    index = faiss.IndexFlatL2(768)
    index.add(vectors)
    metadata_list = [entry["metadata"] for entry in final_index_entries]



    faiss.write_index(index, "index.faiss")
    with open("metadata.pkl", "wb") as f:
        pickle.dump(metadata_list, f)


if __name__ == "__main__":
    run_pipeline("data/pdfs")
            
    

        

        






    

