from horag.clean import clean_text


def test_crlf_to_lf():
    assert clean_text("a\r\nb\rc") == "a\nb\nc"


def test_strips_trailing_whitespace():
    assert clean_text("a  \nb\t\n") == "a\nb"


def test_collapses_blank_lines():
    assert clean_text("a\n\n\n\nb") == "a\n\nb"


def test_keeps_indentation():
    assert clean_text("def f():\n    return 1") == "def f():\n    return 1"


def test_removes_control_and_format_chars():
    assert clean_text("a\x00b co\u00adoperate\x0c") == "ab cooperate"


def test_keeps_tabs_inside_lines():
    assert clean_text("a\tb") == "a\tb"


def test_unicode_nfc():
    assert clean_text("e\u0301") == "\u00e9"


def test_strips_outer_blank_lines():
    assert clean_text("\n\n  abc\n\n") == "  abc"


def test_keeps_curly_quote():
    assert clean_text("O\u2019Reilly") == "O\u2019Reilly"
