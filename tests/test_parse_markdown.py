from pathlib import Path

from horag.documents import Source
from horag.parse_markdown import parse_markdown

SRC = Source(name="primer")


def md(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "docs" / "x.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_splits_by_heading_path(tmp_path):
    s = parse_markdown(md(tmp_path, "# A\nintro\n## B\nbody b\n# C\nbody c"), SRC, tmp_path)
    assert [(x.heading, x.text) for x in s] == [("A", "intro"), ("A > B", "body b"), ("C", "body c")]


def test_text_before_first_heading(tmp_path):
    assert parse_markdown(md(tmp_path, "preface\n# A\nbody"), SRC, tmp_path)[0].heading == ""


def test_heading_without_body_is_skipped(tmp_path):
    assert [x.heading for x in parse_markdown(md(tmp_path, "# A\n## B\nbody"), SRC, tmp_path)] == ["A > B"]


def test_hash_inside_code_fence_is_not_heading(tmp_path):
    s = parse_markdown(md(tmp_path, "# A\n```bash\n# not a heading\necho hi\n```"), SRC, tmp_path)
    assert len(s) == 1 and "# not a heading" in s[0].text


def test_hashtag_without_space_is_not_heading(tmp_path):
    assert len(parse_markdown(md(tmp_path, "# A\n#hashtag text"), SRC, tmp_path)) == 1


def test_relative_posix_path_and_no_page(tmp_path):
    s = parse_markdown(md(tmp_path, "# A\nbody"), SRC, tmp_path)[0]
    assert s.path == "docs/x.md" and s.page is None and s.source == SRC


def test_bom_and_crlf(tmp_path):
    p = tmp_path / "w.md"
    p.write_bytes(b"\xef\xbb\xbf# A\r\nbody\r\n")
    assert [(x.heading, x.text) for x in parse_markdown(p, SRC, tmp_path)] == [("A", "body")]


def test_closing_hashes_removed(tmp_path):
    assert parse_markdown(md(tmp_path, "## A ##\nbody"), SRC, tmp_path)[0].heading == "A"


def test_hash_ending_a_word_is_kept(tmp_path):
    assert parse_markdown(md(tmp_path, "# C#\nbody"), SRC, tmp_path)[0].heading == "C#"


def test_tilde_fence(tmp_path):
    assert len(parse_markdown(md(tmp_path, "# A\n~~~\n# not a heading\n~~~"), SRC, tmp_path)) == 1


def test_indented_fence(tmp_path):
    assert len(parse_markdown(md(tmp_path, "# A\n  ```\n# not a heading\n  ```"), SRC, tmp_path)) == 1


def test_fence_closes_only_with_its_own_marker(tmp_path):
    s = parse_markdown(md(tmp_path, "# A\n````\n```\n# not a heading\n````\n# B\nb"), SRC, tmp_path)
    assert [x.heading for x in s] == ["A", "B"] and "# not a heading" in s[0].text
