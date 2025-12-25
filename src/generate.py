from openai import OpenAI, OpenAIError
from dotenv import load_dotenv
import os

# For your query / retrieval pipeline
from .query import query

load_dotenv()  # Load .env if present

# Initialize client (will use OPENAI_API_KEY from env)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate(question, chunk_list):
    context = "\n\n".join(chunk['chunk_text'] for chunk in chunk_list)
    source_consolidation = [chunk["source_name"] for chunk in chunk_list]

    prompt = f""" 
    You are a helpful assistant. Use the context below to answer the question. 
    Sources:
    {source_consolidation}
    Context:
    {context}
    Question:
    {question}

    Answer:
    """

    try:
        # Try calling OpenAI API
        response = client.chat.completions.create(
            model="gpt-4.1",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=300
        )
        answer = response.choices[0].message.content.strip()
    except OpenAIError as e:
        # If API fails (quota, invalid key, network), return a mock answer
        print(f"[WARNING] OpenAI API call failed: {e}. Using mocked answer.")
        answer = "This is a mocked answer for testing purposes."

    return answer, source_consolidation


