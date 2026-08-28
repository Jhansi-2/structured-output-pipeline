import fitz

from src.pdf_processor import extract_text_from_pdf


def create_test_pdf(file_path):
    """Create a small PDF for testing."""

    document = fitz.open()

    page = document.new_page()

    page.insert_text(
        (72, 72),
        "John Smith\n"
        "Software Developer\n"
        "Python, Java, SQL\n"
        "john.smith@gmail.com"
    )

    document.save(file_path)
    document.close()


def test_extract_text_from_pdf(tmp_path):
    pdf_path = tmp_path / "test_resume.pdf"

    create_test_pdf(str(pdf_path))

    text = extract_text_from_pdf(str(pdf_path))

    assert "John Smith" in text
    assert "Software Developer" in text
    assert "Python" in text
    assert "john.smith@gmail.com" in text