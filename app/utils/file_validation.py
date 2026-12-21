import re
from pathlib import PurePath


def safe_filename(filename: str) -> str:
    name = PurePath(filename).name
    name = re.sub(r"[^A-Za-z0-9._-]", "_", name)
    return name[:200] or "resume.pdf"


def validate_pdf(filename: str, content_type: str, content: bytes, max_mb: int) -> str | None:
    if not filename.lower().endswith(".pdf"):
        return "Only PDF files are supported."
    if content_type not in ("application/pdf", "application/x-pdf"):
        return "The uploaded file type is not PDF."
    if len(content) > max_mb * 1024 * 1024:
        return f"PDF exceeds the {max_mb} MB limit."
    if not content.startswith(b"%PDF-"):
        return "The file does not have a valid PDF signature."
    return None
