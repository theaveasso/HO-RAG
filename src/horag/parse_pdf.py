from pathlib import Path

from horag.documents import Section, Source


def parse_pdf(path: Path, source: Source) -> list[Section]:
    """Extract one cleaned Section per non-empty page with its table-of-contents heading path.

    - page: 1-based page number
    - heading: titles of the deepest TOC entry starting on or before the page, with its parents,
      joined by " > " (e.g. "Chapter 2 > Document Parsing"); "" if the PDF has no TOC
    - text: passed through clean_text; pages with no text are skipped
    - a missing file raises pymupdf.FileNotFoundError, a non-PDF raises pymupdf.FileDataError (let PyMuPDF raise them)

    Hint: doc.get_toc() returns [level, title, page] rows. page.get_text() returns ONE string for the page.

    Book: Ch 2 "Document Parsing", PDF p.67-78.
    """
    raise NotImplementedError
