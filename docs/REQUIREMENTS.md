# Requirements Traceability Matrix

| Requirement | Implementing File(s) | How to Check |
|---|---|---|
| A4 paper, 2 cm margins on all sides | `preamble/layout.tex` | Run `pdfinfo` on built PDF (expect ~595 x 842 pt) and `pdftotext -bbox-layout` for left/top/right coordinates (~56.7 pt = 2 cm). |
| Body Arial 11 pt, justified, hyphenation; fail if Arial missing | `config.tex`, `preamble/fonts.tex` | Run `pdffonts` (Arial embedded); check `\f@size` log line in `citation-test.log` (`11`); scan logs for `No hyphenation patterns`. |
| Headings Arial 12 pt bold (all 3 levels) | `preamble/headings.tex` | Check `\f@size` log lines for `\section`, `\subsection`, `\subsubsection` in `citation-test.log` (`12`). |
| Line spacing 1.5 (body text & bibliography) | `preamble/layout.tex` | Check `\the\baselineskip` log line in `citation-test.log` and visually inspect PDF (see `docs/HUMAN_CHECKLIST.md`). |
| Footnotes Arial 10 pt, justified | `preamble/layout.tex` | Check `\f@size` log line inside footnote in `citation-test.log` (`10`) and inspect rendered footnote. |
| Paragraphs: 6 pt after, no first-line indent | `preamble/layout.tex` | Inspect `pdftotext -bbox-layout` x-coordinates across consecutive paragraphs and visual spacing. |
| No underlining, sparing italics | All `.tex` files | Grep `.tex` files for `\underline` (expect none). |
| Three heading levels: `1`, `1.1`, `1.1.1` (no trailing dot on level 1) | `preamble/headings.tex` | Run `pdftotext` on `citation-test.pdf` and verify heading numbers and `tocdepth=3` in TOC. |
| Only text-part chapters numbered; front/back matter unnumbered and in TOC (except title page and TOC) | `frontmatter/*.tex`, `backmatter/*.tex`, `preamble/environments.tex` | Inspect TOC in `pdftotext` output of `citation-test.pdf` and `main.pdf`. |
| Page numbers centered at bottom, no headers | `preamble/layout.tex` | Inspect page footers/headers via `pdftotext -layout` and rendered page images. |
| Page numbering: Title page I (hidden), front matter Roman II+, text & back matter Arabic 1+ | `frontmatter/titlepage.tex`, `main.tex`, `backmatter/*.tex` | Extract footer line per page with `pdftotext -layout` on `citation-test.pdf`. |
| Component order (title page -> TOC -> LOF/LOT -> abbreviations -> text -> bibliography -> LOA -> appendices) | `main.tex` | Verify page order in `citation-test.pdf` TOC and `pdftotext` output. |
| Title page: 9 fields (`\essaytitle`, `\essaytype`, `\coursename`, `\coursecode`, `\courseofstudy`, `\authorname`, `\matriculationnumber`, `\tutorname`, `\submissiondate`, no key prefixes) + `\extratitlepagefields`, placeholder values in `config.tex` | `config.tex`, `frontmatter/titlepage.tex` | Verify page 1 text of `main.pdf` / `citation-test.pdf` with `pdftotext`. |
| Component titles defined once in `config.tex` | `config.tex`, `frontmatter/*.tex`, `backmatter/*.tex`, `preamble/environments.tex` | Inspect `config.tex` and check rendered section titles in `pdftotext` output. |
| Figures and tables: `Fig. N` / `Tab. N` top captions, matching LOF/LOT labels, 10 pt source-line macros | `preamble/floats.tex` | Verify captions, LOF/LOT entries, and all 6 source macros in `citation-test.pdf`. |
| Long quotes (>40 words): 1.27 cm left indent, no right indent, no quotes | `preamble/environments.tex` | Measure quote x-coordinates with `pdftotext -bbox-layout` (~56.7 + 36 = ~92.7 pt) and inspect text. |
| Reference list: alphabetical, left-aligned, 1.27 cm hanging indent, 1.5 spacing, no `urldate`, `useprefix=true`, URL breaks | `preamble/bibliography.tex`, `backmatter/bibliography.tex` | Verify sorting, `von` prefix, absent retrieval dates, hanging indent (~92.7 pt on wrapped lines) in `citation-test.pdf`. |
| In-text citations: italic, one font-size step smaller; narrative citations style only year/locators; bibliography and source lines unchanged | `preamble/bibliography.tex`, `preamble/floats.tex` | Inspect `citation-test.pdf` fonts and text boxes for italicized `\small` parenthetical citations and narrative year/locator formatting; verify bibliography/source-line fonts remain unchanged. |
| Appendices: `Appendix A: Title`, unnumbered, listed in TOC and `List of appendices` (`loa`) | `preamble/environments.tex`, `backmatter/appendices.tex` | Verify `List of appendices`, TOC entries, and appendix headings in `citation-test.pdf`. |
