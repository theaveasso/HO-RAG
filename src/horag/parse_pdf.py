from pathlib import Path

import pymupdf

from horag.clean import clean_text
from horag.documents import Section, Source


def parse_pdf(path: Path, source: Source) -> list[Section]:
    """Extract one cleaned Section per non-empty page with its table-of-contents heading path."""
    sections = []
    with pymupdf.open(path) as doc:
        toc = doc.get_toc()
        current_headings: list[str] = []
        next_toc_row = 0

        for page_number, page in enumerate(doc.pages(), start=1):
            while next_toc_row < len(toc):
                level, title, start_page = toc[next_toc_row]
                if start_page > page_number:
                    break
                current_headings = current_headings[: level - 1] + [title]
                next_toc_row += 1

            text = clean_text(page.get_text())
            if text == "":
                continue

            heading = " > ".join(current_headings)
            sections.append(Section(source=source, text=text, heading=heading, page=page_number))

    return sections
