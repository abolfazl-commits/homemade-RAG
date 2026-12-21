# from itertools import batched
from pdf_rag.chunk import chunk_text
from pdf_rag.embeddings import get_context
from pdf_rag.pdf import parse_pdf
from pdf_rag.llm import get_answer

question = input("What is your question? \n")

pages = parse_pdf()
for page in pages:
    chunk_text(page["text"])

print(get_answer(question, get_context(question)))