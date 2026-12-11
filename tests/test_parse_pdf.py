import pymupdf
import pytest

from horag.documents import Source
from horag.parse_pdf import parse_pdf
from tests.helpers import make_pdf

SRC = Source(name="book")


def test_one_section_per_page(tmp_path):
    pdf = make_pdf(tmp_path / "b.pdf", ["Intro text.", "Parsing text."], [])
    sections = parse_pdf(pdf, SRC)
    assert [s.page for s in sections] == [1, 2]
    assert "Intro text." in sections[0].text and sections[0].source == SRC


def test_heading_is_deepest_toc_entry(tmp_path):
    toc: list[list[int | str]] = [[1, "Chapter 2", 1], [2, "Document Parsing", 2], [1, "Chapter 3", 4]]
    pdf = make_pdf(tmp_path / "b.pdf", ["a", "b", "c", "d"], toc)
    assert [s.heading for s in parse_pdf(pdf, SRC)] == [
        "Chapter 2",
        "Chapter 2 > Document Parsing",
        "Chapter 2 > Document Parsing",
        "Chapter 3",
    ]


def test_no_toc_gives_empty_heading(tmp_path):
    assert parse_pdf(make_pdf(tmp_path / "b.pdf", ["a"], []), SRC)[0].heading == ""


def test_skips_empty_pages(tmp_path):
    assert [s.page for s in parse_pdf(make_pdf(tmp_path / "b.pdf", ["A", "", "B"], []), SRC)] == [1, 3]


def test_text_is_cleaned(tmp_path):
    text = parse_pdf(make_pdf(tmp_path / "b.pdf", ["one   \n\n\n\ntwo"], []), SRC)[0].text
    assert "\n\n\n" not in text and not any(line.endswith(" ") for line in text.splitlines())


def test_missing_file_raises(tmp_path):
    with pytest.raises(pymupdf.FileNotFoundError):
        parse_pdf(tmp_path / "nope.pdf", SRC)
