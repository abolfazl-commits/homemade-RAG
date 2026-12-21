# from itertools import batched
from pdf_rag.chunk import chunk_text
from pdf_rag.embeddings import generate_embeddings, get_context
from pdf_rag.pdf import parse_pdf
from pdf_rag.llm import get_answer

pages = parse_pdf()

generate_embeddings(pages)




question = input("What is your question? \n")

print(get_answer(question, get_context(question)))