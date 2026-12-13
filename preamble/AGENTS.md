# Template Maintenance Rules (`preamble/AGENTS.md`)

Rules for modifying `preamble/`, `config.tex`, `frontmatter/`, `backmatter/`, `tests/`, or curating `references.bib`. Formatting follows IU's "Guidelines for the Creation of a Research Essay" via closest LaTeX equivalents to MS Word.

## Commands & Verification

- `make test`: Builds `tests/citation-test.tex` with `tests/test.bib` and the real `config.tex`, `preamble/`, `frontmatter/`, and `backmatter/bibliography.tex` into `build/test/` (needs no `references.bib`). Do not edit `tests/EXPECTED.md` to match new results; record intentional test updates in `tests/ACTUAL.md`.
- `make preflight`, `make clean`.
- After changing `preamble/`, run `make test`, `make`, and `make check`.
- Note: `make check` does not flag bracketed metadata placeholders in `config.tex` (e.g., `[Title of the essay]`); verify `config.tex` manually before final submission.

## Template Layout

- `config.tex`: All user settings, defined with `\providecommand` and containing no package-dependent code. Holds `\essaylanguage`, `\essayfont` (`Arial`), `\essaylogo` (`assets/IU logo.png`), `\bibresource`, the 6 component titles, 9 title-page metadata fields (`\essaytitle`, `\essaytype`, `\coursename`, `\coursecode`, `\courseofstudy`, `\authorname`, `\matriculationnumber`, `\tutorname`, `\submissiondate`) plus `\extratitlepagefields`, and visibility flags (`\ifshowlistoffigures`, `\ifshowlistoftables`, `\ifshowabbreviations`, `\ifshowlistofappendices`, `\ifshowappendices`). Disable unused optional components with `\show...false` (e.g., `\showlistoffiguresfalse`).
- `main.tex`: Loads `config.tex`, `preamble/*`, `frontmatter/*`, flowing `chapters/*` (no forced page breaks between chapters), and `backmatter/*`.
- `preamble/`: `fonts.tex`, `layout.tex`, `headings.tex`, `bibliography.tex`, `floats.tex`, `environments.tex`.
- `frontmatter/`: `titlepage.tex`, `toc.tex`, `lists.tex`, `abbreviations.tex`.
- `backmatter/`: `bibliography.tex`, `appendices.tex`.
- `docs/`: `REQUIREMENTS.md` (requirement-to-file mapping and checks), `ASSUMPTIONS.md` (decisions IU does not specify), `HUMAN_CHECKLIST.md` (visual/pre-submission checks).
- `tests/`: `citation-test.tex`, `test.bib`, `EXPECTED.md`, `ACTUAL.md`.

## Modification Boundaries

- Read `docs/REQUIREMENTS.md` before changing `preamble/`. Do not alter fonts, margins, spacing, page numbering, or heading formats without checking it.
- Only text chapters are numbered (`1`, `1.1`, `1.1.1`; no trailing period on level 1); lists, abbreviations, bibliography, list of appendices, and appendices are unnumbered and listed in the TOC (title page and TOC are excluded). `\appendixsection{Title}` renders `Appendix A: Title` and adds entries to the TOC and List of appendices.
- Line spacing is `\onehalfspacing` (whether this matches MS Word's 1.5 is unverified; see `docs/HUMAN_CHECKLIST.md`). IU's baseline length is 12–15 pages of text (unspecified whether bibliography/appendices count).
- Add a package only with a stated reason in `docs/ASSUMPTIONS.md`, loaded from a file in `preamble/`.
- Record any decision IU does not specify in `docs/ASSUMPTIONS.md`. Report a requirement as met only after measuring or inspecting build output; list unverifiable items in `docs/HUMAN_CHECKLIST.md`; update `docs/REQUIREMENTS.md` and `tests/ACTUAL.md` if `preamble/` changes alter behavior.

## `references.bib` Curation (IU Rules)

The template cannot enforce these rules; verify them when editing `references.bib`:

- Include the DOI when one exists. Otherwise include a URL only for publicly accessible sources; omit URLs for non-public sources without a DOI and cite them as print.
- For books, edited-volume chapters, and journal articles, use the year of publication if dates differ.
- IU never requires retrieval dates (suppressed by the template).
- Personal communication (interviews, notes, letters, emails, non-public internal documents) gets no `.bib` entry (IU citation guidelines, section 2.2.4). Interviews require a word-for-word appendix transcript with name, date, location (or "by telephone"), and consent to be named (otherwise anonymized as "Expert A").