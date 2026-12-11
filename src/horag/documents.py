import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(slots=True, kw_only=True, frozen=True)
class Source:
    name: str
    url: str = ""
    license: str = ""
    attribution: str = ""


@dataclass(slots=True, kw_only=True, frozen=True)
class Section:
    source: Source
    text: str
    heading: str = ""  # heading path joined with " > "
    page: int | None = None  # 1-based for PDFs, None for Markdown
    path: str = ""  # posix path relative to the source root


def save_sections(path: Path, sections: list[Section]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        for section in sections:
            f.write(json.dumps(asdict(section), ensure_ascii=False) + "\n")


def load_sections(path: Path) -> list[Section]:
    sections = []
    with path.open(encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            row["source"] = Source(**row["source"])
            sections.append(Section(**row))
    return sections
