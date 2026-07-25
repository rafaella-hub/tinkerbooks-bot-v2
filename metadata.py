import io
from pypdf import PdfReader
from ebooklib import epub


def extract_pdf_info(file_bytes):
    """
    Retorna (titulo, autor) de um PDF.
    """

    try:
        pdf = PdfReader(io.BytesIO(file_bytes))

        title = None
        author = None

        if pdf.metadata:
            title = pdf.metadata.get("/Title")
            author = pdf.metadata.get("/Author")

        return title, author

    except Exception:
        return None, None


def extract_epub_info(file_bytes):
    """
    Retorna (titulo, autor) de um EPUB.
    """

    try:
        book = epub.read_epub(io.BytesIO(file_bytes))

        title_data = book.get_metadata("DC", "title")
        author_data = book.get_metadata("DC", "creator")

        title = (
            title_data[0][0]
            if title_data
            else None
        )

        author = (
            author_data[0][0]
            if author_data
            else None
        )

        return title, author

    except Exception:
        return None, None
