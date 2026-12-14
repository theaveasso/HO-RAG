from pathlib import Path

from horag.clean import clean_text
from horag.documents import Section, Source


def parse_markdown(path: Path, source: Source, root: Path) -> list[Section]:
    """Split a Markdown file into cleaned Sections by heading path, ignoring headings inside code fences."""
    lines = path.read_text(encoding="utf-8-sig").splitlines()

    current_lines: list[str] = []
    blocks = [("", current_lines)]
    current_headings: list[str] = []
    fence = ""  # opening marker of the code block we are in, "" outside code

    for line in lines:
        marker = fence_marker(line)
        if fence == "":
            fence = marker
        elif marker.startswith(fence):
            fence = ""

        level = 0 if fence or marker else heading_level(line)
        if level == 0:
            current_lines.append(line)
            continue

        title = line[level:].strip()
        # A closing run of "#" counts only when separated by a space ("## A ##"), so "C#" keeps its hash.
        without_closing = title.rstrip("#")
        if without_closing == "" or without_closing.endswith(" "):
            title = without_closing.rstrip()
        current_headings = current_headings[: level - 1] + [title]
        current_lines = []
        blocks.append((" > ".join(current_headings), current_lines))

    relative_path = path.relative_to(root).as_posix()
    sections = []
    for heading, block_lines in blocks:
        text = clean_text("\n".join(block_lines))
        if text == "":
            continue
        sections.append(Section(source=source, text=text, heading=heading, path=relative_path))

    return sections


def fence_marker(line: str) -> str:
    """Return the run of 3+ backticks or tildes that opens or closes a code fence ("```", "~~~~"), else ""."""
    stripped = line.lstrip(" ")
    char = stripped[:1]
    if len(line) - len(stripped) > 3 or char not in ("`", "~"):
        return ""
    run = len(stripped) - len(stripped.lstrip(char))
    return char * run if run >= 3 else ""


def heading_level(line: str) -> int:
    """Return 1-6 for a heading line like "## Title", 0 for anything else."""
    hashes = len(line) - len(line.lstrip("#"))
    if 1 <= hashes <= 6 and line[hashes : hashes + 1] == " ":
        return hashes
    return 0
