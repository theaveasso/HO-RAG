from horag.documents import Section, Source, load_sections, save_sections


def test_roundtrip(tmp_path):
    src = Source(name="primer", license="CC BY 4.0")
    sections = [
        Section(source=src, text="O’Reilly café", heading="A > B", path="docs/x.md"),
        Section(source=src, text="page text", page=3),
    ]
    out = tmp_path / "nested" / "s.jsonl"
    save_sections(out, sections)
    assert load_sections(out) == sections
    assert out.read_bytes().count(b"\n") == 2 and b"\r\n" not in out.read_bytes()
    assert "O’Reilly".encode() in out.read_bytes()
