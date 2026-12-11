from pathlib import Path

import pymupdf


def make_pdf(path: Path, pages: list[str], toc: list[list[int | str]]) -> Path:
    doc = pymupdf.open()
    for text in pages:
        page = doc.new_page()
        if text:
            page.insert_textbox(page.rect + (72, 72, -72, -72), text)
    doc.set_toc(toc)
    doc.save(path)
    return path
