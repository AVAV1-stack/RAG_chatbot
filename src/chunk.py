# chunk.py
def make_chunks(texts, chunk_size, overlap):
    assert chunk_size > overlap, "chunk_size must be greater than overlap"
    chunk_list = []
    for i in range(0, len(texts), chunk_size - overlap):
        if i + chunk_size < len(texts):
            new_chunk = texts[i:i + chunk_size]
        else:
            new_chunk = texts[i:len(texts)]
        chunk_list.append(new_chunk)
    return chunk_list




