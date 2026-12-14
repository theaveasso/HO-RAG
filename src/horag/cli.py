import argparse
import sys
from fnmatch import fnmatch
from pathlib import Path

import pymupdf

from horag.documents import Section, Source, save_sections
from horag.parse_markdown import parse_markdown
from horag.parse_pdf import parse_pdf


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="horag")
    commands = parser.add_subparsers(dest="command", required=True)

    parse = commands.add_parser("parse", help="parse a PDF file or a directory of Markdown into sections")
    parse.add_argument("path", type=Path, help="a .pdf file or a directory of .md files")
    parse.add_argument("--name", required=True, help="source name; also the output file name")
    parse.add_argument("--url", default="")
    parse.add_argument("--license", default="")
    parse.add_argument("--attribution", default="")
    parse.add_argument("--exclude", nargs="*", default=[], help="glob on the relative path, e.g. 'README-*.md'")
    parse.add_argument("--out", type=Path, default=Path("data/parsed"))

    args = parser.parse_args(argv)
    source = Source(name=args.name, url=args.url, license=args.license, attribution=args.attribution)
    try:
        sections = parse_source(args.path, source, args.exclude)
    except (FileNotFoundError, ValueError, pymupdf.FileDataError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    out = args.out / f"{args.name}.jsonl"
    save_sections(out, sections)
    print(f"{len(sections)} sections, {sum(len(s.text) for s in sections)} chars -> {out}")
    return 0


def parse_source(path: Path, source: Source, exclude: list[str]) -> list[Section]:
    if path.is_dir():
        sections = []
        for file in sorted(path.rglob("*.md")):
            relative = file.relative_to(path).as_posix()
            if any(fnmatch(relative, pattern) for pattern in exclude):
                continue
            sections.extend(parse_markdown(file, source, path))
        return sections
    if not path.exists():
        raise FileNotFoundError(f"{path} does not exist")
    if path.suffix.lower() != ".pdf":
        raise ValueError(f"{path} is not a .pdf file or a directory")
    return parse_pdf(path, source)
