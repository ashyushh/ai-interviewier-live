import fitz


def extract_pdf(path: str) -> str:
    text_parts = []
    with fitz.open(path) as document:
        if document.needs_pass:
            raise ValueError("Encrypted PDFs are not supported.")
        for page in document:
            text_parts.append(page.get_text("text"))
    text = "\n".join(text_parts)
    return " ".join(text.split())
