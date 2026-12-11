import unicodedata


def clean_text(text: str) -> str:
    """Normalize extracted text without changing its meaning or code indentation."""
    text = unicodedata.normalize("NFC", text)
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    kept_chars = []
    for ch in text:
        if ch in "\n\t" or unicodedata.category(ch) not in ("Cc", "Cf"):
            kept_chars.append(ch)
    text = "".join(kept_chars)

    lines = []
    prev_blank = True
    for line in text.split("\n"):
        line = line.rstrip()
        is_blank = line == ""
        if is_blank and prev_blank:
            continue
        lines.append(line)
        prev_blank = is_blank

    return "\n".join(lines).strip("\n")
