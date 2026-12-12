# IU Master's Research Essay LaTeX Skeleton

Modular XeLaTeX + Biber (`biblatex-apa`) template implementing the formatting and APA 7 citation rules of IU International University of Applied Sciences.

## Requirements

- TeX Live (with `xelatex`, `biber`, `fontspec`, `babel`, `biblatex`, `biblatex-apa`, `csquotes`, `geometry`, `setspace`, `titlesec`, `caption`, `graphicx`)
- Installed `Arial` font
- Optional verification utilities: `pdfinfo`, `pdffonts`, `pdftotext`, `pdftoppm`

Verify the environment with:

```bash
make preflight
```

## Usage

1. Edit metadata, language, and optional-component flags in `config.tex`.
2. Place your bibliography file at `references.bib` in the project root.
3. Write or paste essay content into `chapters/*.tex`, abbreviations into `frontmatter/abbreviations.tex`, and appendices into `backmatter/appendices.tex`.
4. Build the essay PDF into `build/main.pdf`:

```bash
make
```

5. Run the citation and formatting test suite (outputs to `build/test/citation-test.pdf`, does not require `references.bib`):

```bash
make test
```

6. Scan `.tex` files and build logs for unresolved placeholders, missing locators, undefined citations/references, or missing hyphenation patterns:

```bash
make check
```

7. Remove build artifacts:

```bash
make clean
```

## Preparing references.bib

The build does not validate the content of user-supplied `references.bib` entries against IU's data rules. Follow these rules when maintaining `references.bib`:

- **DOI or URL:** Give the DOI when one exists. If there is no DOI, give the URL only for publicly accessible sources. For a source that is not publicly accessible (for example, behind a password-protected database or eBook platform) and has no DOI, omit the URL and cite it as a print version.
- **Dates:** For books, chapters in edited volumes, and journal articles, use the year of publication if different dates are encountered (an IU deviation from APA).
- **Personal communication:** Interviews, conversation notes, letters, emails, and internal documents not available to the public are cited in the text only and must not have a `.bib` entry or reference-list entry (see IU's citation guidelines, section 2.2.4, for interview transcripts and consent).

## Project Layout

- `main.tex` — Master document
- `config.tex` — User settings, metadata, component titles, and optional flags
- `preamble/` — Modular LaTeX configuration (`fonts.tex`, `layout.tex`, `headings.tex`, `bibliography.tex`, `floats.tex`, `environments.tex`)
- `frontmatter/` — Title page, table of contents, lists of figures/tables, abbreviations
- `chapters/` — Numbered text chapters (`01-introduction.tex` through `06-conclusion.tex`)
- `backmatter/` — Bibliography and appendices
- `scripts/` — `preflight.sh` and `check.sh`
- `tests/` — `citation-test.tex`, `test.bib`, `EXPECTED.md`, `ACTUAL.md`
- `docs/` — `REQUIREMENTS.md`, `ASSUMPTIONS.md`, `HUMAN_CHECKLIST.md`
