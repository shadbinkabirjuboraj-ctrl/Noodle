
import pytest
from unittest.mock import patch, MagicMock

from app.services.pdf import extract_pdf_pages


def create_mock_reader(page_texts, encrypted=False):
    reader = MagicMock()
    reader.is_encrypted = encrypted

    pages = []

    for text in page_texts:
        page = MagicMock()
        page.extract_text.return_value = text
        pages.append(page)

    reader.pages = pages
    return reader


def test_extract_single_page():
    reader = create_mock_reader(["Hello Noodle"])

    with patch("app.services.pdf.PdfReader", return_value=reader):
        pages = extract_pdf_pages(b"valid PDF bytes")

    assert len(pages) == 1
    assert pages[0]["page_number"] == 1
    assert pages[0]["content"] == "Hello Noodle"


def test_extract_three_pages():
    reader = create_mock_reader([
        "Page one",
        "Page two",
        "Page three"
    ])

    with patch("app.services.pdf.PdfReader", return_value=reader):
        pages = extract_pdf_pages(b"valid PDF bytes")

    assert len(pages) == 3
    assert [page["page_number"] for page in pages] == [1, 2, 3]
    assert [page["content"] for page in pages] == [
        "Page one",
        "Page two",
        "Page three"
    ]


def test_empty_pdf_input():
    with pytest.raises(ValueError):
        extract_pdf_pages(b"")


def test_broken_pdf():
    from pypdf.errors import PdfReadError

    with patch(
        "app.services.pdf.PdfReader",
        side_effect=PdfReadError("Broken PDF")
    ):
        with pytest.raises(ValueError):
            extract_pdf_pages(b"invalid PDF")


def test_encrypted_pdf():
    reader = create_mock_reader([], encrypted=True)

    with patch("app.services.pdf.PdfReader", return_value=reader):
        with pytest.raises(ValueError, match="encrypted"):
            extract_pdf_pages(b"valid PDF bytes")


def test_pdf_over_100_pages():
    reader = create_mock_reader(["Page"] * 101)

    with patch("app.services.pdf.PdfReader", return_value=reader):
        with pytest.raises(ValueError, match="100"):
            extract_pdf_pages(b"valid PDF bytes")


def test_pdf_with_no_extractable_text():
    reader = create_mock_reader(["", None, "   "])

    with patch("app.services.pdf.PdfReader", return_value=reader):
        pages = extract_pdf_pages(b"valid PDF bytes")

    assert len(pages) == 3

    for page in pages:
        assert page["content"] == ""
