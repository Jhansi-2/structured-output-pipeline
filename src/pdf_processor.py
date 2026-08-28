import fitz


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract text from all pages of a PDF file.

    Args:
        file_path: Path to the PDF file.

    Returns:
        Extracted text as a single string.
    """

    try:
        document = fitz.open(file_path)

    except Exception as exc:
        raise ValueError(
            f"Unable to open PDF: {exc}"
        ) from exc

    pages = []

    try:
        for page in document:
            text = page.get_text()

            if text.strip():
                pages.append(text.strip())

    finally:
        document.close()

    if not pages:
        raise ValueError(
            "No readable text was found in the PDF."
        )

    return "\n\n".join(pages)