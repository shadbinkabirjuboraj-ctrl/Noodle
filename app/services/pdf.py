from io import BytesIO
from pypdf import PdfReader
from pypdf.errors import PdfReadError

MAX_PDF_PAGES = 100
def extract_pdf_pages(pdf_content: bytes):
    """
    Extracts the contents from the uploaded PDF
    """
    if not pdf_content:
        raise ValueError("Pdf is empty")

    try:                                                        # Extracts the texts
        reader = PdfReader(BytesIO(pdf_content), strict=True)
        if reader.is_encrypted:
            raise ValueError("Pdf is encrypted")
        if len(reader.pages) > MAX_PDF_PAGES:
            raise ValueError(f"Pdf is too big (Limit is {MAX_PDF_PAGES} pages)")

        document_pages = []
        for x,y in enumerate(reader.pages):
            content = y.extract_text() or ""

            document_pages.append({
                "page_number": x + 1,
                "content": content.strip(),
            })

        return document_pages
    except PdfReadError as e:
        raise ValueError(f"PDF error: {e}") from e