from pathlib import Path

from horag.documents import Section, Source


def parse_markdown(path: Path, source: Source, root: Path) -> list[Section]:
    """Split a Markdown file into cleaned Sections by heading path, ignoring headings inside code fences.

    - headings: ATX only, "#" to "######" followed by a space; a heading of level n replaces
      everything at level >= n in the heading path
    - lines starting with three backticks open or close a code fence; nothing inside a fence is a heading
    - heading: heading path joined by " > "; text before the first heading gets ""
    - text: passed through clean_text; sections whose cleaned text is empty are skipped
    - path: path relative to root, posix style ("docs/x.md"); page is None
    - read the file with encoding="utf-8-sig" (strips a Windows BOM)

    Book: Ch 2 "Document Parsing" and the start of "Text Chunking", PDF p.67-88.
    """
    raise NotImplementedError
