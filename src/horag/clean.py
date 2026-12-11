def clean_text(text: str) -> str:
    """Normalize extracted text without changing its meaning or code indentation.

    Rules (pinned by tests/test_clean.py):
    - Unicode NFC normalization
    - "\\r\\n" and "\\r" become "\\n"
    - delete characters in Unicode categories Cc and Cf, except "\\n" and "\\t"
    - strip trailing whitespace on each line; keep leading indentation
    - at most one blank line in a row
    - drop blank lines at the start and end

    Book: Ch 2 "Document Parsing", PDF p.67-78.
    """
    raise NotImplementedError
