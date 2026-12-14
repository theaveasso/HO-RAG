# M0: Parsing findings

M0 turns two sources into clean text sections, saved as JSONL in `data/parsed/`:

- **The RAG book** (PDF): one section per page, with the chapter path from the table of contents.
- **system-design-primer** (Markdown repo, CC BY 4.0): one section per heading.

## Commands

```bash
uv run horag parse "data/Hands-On RAG for Production Design, Develop, and Deploy Production-Ready RAG Applications.pdf" --name rag-book
uv run horag parse data/sources/system-design-primer --name system-design-primer \
  --url https://github.com/donnemartin/system-design-primer --license "CC BY 4.0" \
  --attribution "Donne Martin, system-design-primer" \
  --exclude "*README-*.md" "TRANSLATIONS.md" "CONTRIBUTING.md" ".github/*"
```

## Results

| Source | Sections | Characters | Section size (median / max) | Time |
|---|---|---|---|---|
| RAG book | 524 | 749k | 1,515 / 2,369 chars | < 1 s |
| system-design-primer | 357 | 232k | 316 / 6,543 chars | < 1 s |

## What works

- **Book headings are good.** Almost every page knows where it is, for example
  `2. The Base RAG Stack > Document Parsing > Extracting Text from Various File Formats`.
  Only 5 pages at the very start have no heading.
- **Book text is clean.** No page numbers or repeated headers in the text, no broken characters (`�`).
- **Hyphens are real.** Words like `real-time` and `fine-tune` are split across two lines, but the hyphen is part
  of the word, so the text is correct.
- **Primer code blocks stay whole.** `# comments` inside code are not mistaken for headings, and indentation is kept.

## What went wrong (and was fixed)

- **Translated copies got in.** The primer has Chinese copies of each solution in subfolders
  (`solutions/.../README-zh-Hans.md`). The pattern `README-*.md` only matched files at the top level, so the
  copies were parsed too: about 20,000 Chinese characters and a duplicate of every solution.
  The pattern `*README-*.md` catches them. I also skip `TRANSLATIONS.md`, `CONTRIBUTING.md` and `.github/`,
  which are about the project, not about system design. Result: 578 sections down to 357.

## Problems to fix before chunking (M1)

**In the primer:**

1. **HTML image blocks.** Many sections start with `<p align="center"><img ...></p>` and a "Source: ..." link.
   This is noise for search. The source credit might be worth keeping.
2. **Sections that are only links.** "Source(s) and further reading" sections are lists of links, and every
   solution repeats "Refer to the security section". They look relevant to many questions but answer none.
3. **Very uneven sizes.** 80 sections are shorter than 80 characters, and 10 are longer than 4,000.
   Short ones may need to merge with their neighbour; long ones need splitting.

**In the book:**

4. **The Index and front matter.** The Index (46 pages) is a list of keywords. It will match many searches but
   explains nothing. The praise quotes, forewords and author bios are not useful either. Drop them.
5. **Line breaks from the printed page.** Text keeps the line breaks of the PDF. Code samples break into
   pieces (p.142), and tables come out as one cell per line (p.476, Table 9-2). The book warns about this in
   Ch 3 "Why Naive Chunking Fails for Tables".
6. **Paragraphs cut at page ends.** One section per page means a sentence can start on one page and end on the
   next. Chunking should be able to join pages.

## What I learned

- **Removing the wrong documents helped more than any parser change.** One better exclude pattern removed a
  third of the primer sections, all of them duplicates.
- **The two sources fail in opposite ways.** The primer has good structure but noisy markup. The book has clean
  words but lost its structure (tables, code, paragraphs). One chunking method may not suit both.
