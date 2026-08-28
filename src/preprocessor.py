import re


def clean_text(text: str) -> str:
    """
    Clean messy unstructured text before sending it to the AI model.
    """

    if not text:
        return ""

    # Normalize line endings.
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Remove excessive spaces and tabs.
    text = re.sub(r"[ \t]+", " ", text)

    # Remove excessive blank lines.
    text = re.sub(r"\n\s*\n+", "\n\n", text)

    # Normalize common separators.
    text = re.sub(r"\s*[-]{2,}\s*", " - ", text)

    # Remove unnecessary repeated punctuation.
    text = re.sub(r"[!]{2,}", "!", text)
    text = re.sub(r"[.]{3,}", "...", text)

    # Remove leading/trailing whitespace from each line.
    lines = [line.strip() for line in text.split("\n")]

    # Remove empty lines at the beginning/end.
    while lines and not lines[0]:
        lines.pop(0)

    while lines and not lines[-1]:
        lines.pop()

    return "\n".join(lines)