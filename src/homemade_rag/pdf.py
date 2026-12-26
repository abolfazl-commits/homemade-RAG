import fitz
from typing import List

def parse_pdf() -> List:
    pdf = fitz.open("firewall1.pdf")

    pages = []

    for page_number, page in enumerate(pdf):
        text = page.get_text()
        
        pages.append({
            "page": page_number + 1,
            "text": text
        })
    return pages