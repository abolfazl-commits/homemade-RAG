# from itertools import batched
from homemade_rag.embeddings import generate_embeddings, get_context
from homemade_rag.pdf import parse_pdf
from homemade_rag.llm import get_answer

pages = parse_pdf()

generate_embeddings(pages)




question = input("What is your question? \n")

context = get_context(question)
print(get_answer(question, context))