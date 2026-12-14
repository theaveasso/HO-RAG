from horag.cli import main
from horag.documents import load_sections
from tests.helpers import make_pdf


def test_parse_pdf_writes_jsonl(tmp_path, capsys):
    pdf = make_pdf(tmp_path / "b.pdf", ["one", "two"], [])
    assert main(["parse", str(pdf), "--name", "book", "--out", str(tmp_path / "out")]) == 0
    assert len(load_sections(tmp_path / "out" / "book.jsonl")) == 2
    assert "2 sections" in capsys.readouterr().out


def test_parse_markdown_dir(tmp_path):
    (tmp_path / "repo" / "sub").mkdir(parents=True)
    (tmp_path / "repo" / "a.md").write_text("# A\nx", encoding="utf-8")
    (tmp_path / "repo" / "sub" / "b.md").write_text("# B\ny", encoding="utf-8")
    (tmp_path / "repo" / "skip.txt").write_text("# no", encoding="utf-8")
    main(["parse", str(tmp_path / "repo"), "--name", "r", "--license", "MIT", "--out", str(tmp_path)])
    s = load_sections(tmp_path / "r.jsonl")
    assert [x.path for x in s] == ["a.md", "sub/b.md"] and s[0].source.license == "MIT"


def test_exclude_pattern(tmp_path):
    (tmp_path / "repo").mkdir()
    for name in ["README.md", "README-ja.md", "README-zh-Hans.md"]:
        (tmp_path / "repo" / name).write_text("# T\nx", encoding="utf-8")
    main(["parse", str(tmp_path / "repo"), "--name", "r", "--exclude", "README-*.md", "--out", str(tmp_path)])
    assert [x.path for x in load_sections(tmp_path / "r.jsonl")] == ["README.md"]


def test_missing_path_errors(tmp_path, capsys):
    assert main(["parse", str(tmp_path / "nope.pdf"), "--name", "x", "--out", str(tmp_path)]) == 2
    assert capsys.readouterr().err.startswith("error:")


def test_not_pdf_file_errors(tmp_path, capsys):
    txt = tmp_path / "notes.txt"
    txt.write_text("hi", encoding="utf-8")
    assert main(["parse", str(txt), "--name", "x", "--out", str(tmp_path)]) == 2
    assert capsys.readouterr().err.startswith("error:")


def test_corrupt_pdf_errors(tmp_path, capsys):
    bad = tmp_path / "bad.pdf"
    bad.write_bytes(b"not a pdf")
    assert main(["parse", str(bad), "--name", "x", "--out", str(tmp_path)]) == 2
    assert capsys.readouterr().err.startswith("error:")
