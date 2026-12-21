from app.utils.file_validation import validate_pdf


def test_pdf_signature():
    assert validate_pdf("resume.pdf", "application/pdf", b"%PDF-1.7test", 5) is None
    assert validate_pdf("resume.pdf", "application/pdf", b"not pdf", 5)


def test_pdf_type_and_extension():
    assert validate_pdf("resume.txt", "application/pdf", b"%PDF-", 5)
    assert validate_pdf("resume.pdf", "text/plain", b"%PDF-", 5)
