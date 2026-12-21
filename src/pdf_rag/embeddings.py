from pdf_rag.chunk import chunk_text
from sentence_transformers import SentenceTransformer
from typing import List
import chromadb

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
        name="pdf_documents"
    )

def generate_embeddings(pages: List):
    chunks = []
    for page in pages:
        chunks.extend(chunk_text(page["text"]))
        
    embeddings = model.encode(chunks).tolist()
    
    collection.add(
        ids=[f"chunk_{i}" for i in range(len(chunks))],
        documents=chunks,
        embeddings=embeddings
    )

def get_embeddings():
    return collection

def get_context(question):
    query_embeddings = model.encode([question]).tolist()

    results = get_embeddings().query(
        query_embeddings=query_embeddings,
        n_results=3
    )
    
    context = "\n".join(results["documents"][0])
    return context