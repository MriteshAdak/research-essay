# AGENTS.md

LaTeX project for a Master's research essay at IU International University of Applied Sciences. Formatting follows IU's "Guidelines for the Creation of a Research Essay"; citations follow IU's "General Citation Guidelines" (APA 7 with IU-specific rules). IU's guidelines assume MS Word, so each rule is implemented through its closest LaTeX equivalent. Essay prose may be written externally and pasted into `chapters/`, or edited/refined directly in place.

## Environment and commands

XeLaTeX (`TeX Live 2025/dev`), `biber` (`2.20`), and `Arial` installed. Run everything from the project root.

- `make` (or `make pdf`): `xelatex`, `biber`, `xelatex`, `xelatex` into `build/main.pdf`. Stops with an error if `references.bib` is missing.
- `make check`: runs `scripts/check.sh`. Scans `main.tex`, `config.tex`, `preamble/*.tex`, `frontmatter/*.tex`, `chapters/*.tex`, and `backmatter/*.tex` (excluding `tests/`) for `LOCATOR-MISSING`, `PDF-PAGE-`, and `[Placeholder`; scans `build/*.log` and `build/*.blg` for undefined citations/references; and scans `build/*.log` and `build/test/*.log` for `"No hyphenation patterns"`. Exiting non-zero while placeholders remain is expected. Note: it does not flag bracketed metadata placeholders in `config.tex` (e.g., `[Title of the essay]`), so verify `config.tex` manually before final submission.
- `make test`: builds `tests/citation-test.tex` with `tests/test.bib` and the real `config.tex`, `preamble/`, `frontmatter/`, and `backmatter/bibliography.tex` into `build/test/`. Needs no `references.bib`. Do not edit `tests/EXPECTED.md` to match new results; record intentional test updates in `tests/ACTUAL.md`.
- `make preflight`, `make clean`.
- After changing `preamble/`, run `make test`, `make`, and `make check`. After changing `chapters/`, `frontmatter/`, `backmatter/`, `config.tex`, or `references.bib`, run `make` and `make check`.

## Layout

- `config.tex`: all user settings, defined with `\providecommand` and containing no package-dependent code. Holds `\essaylanguage`, `\essayfont` (`Arial`), `\essaylogo` (`assets/IU logo.png`), `\bibresource`, the 6 component titles, 9 title-page metadata fields (`\essaytitle`, `\essaytype`, `\coursename`, `\coursecode`, `\courseofstudy`, `\authorname`, `\matriculationnumber`, `\tutorname`, `\submissiondate`) plus `\extratitlepagefields`, and the flags `\ifshowlistoffigures`, `\ifshowlistoftables`, `\ifshowabbreviations`, `\ifshowlistofappendices`, and `\ifshowappendices`. Switch off unused components with `\show...false` (e.g., `\showlistoffiguresfalse`), as IU requires optional components only when necessary.
- `main.tex`: master document; loads `config.tex`, `preamble/*`, `frontmatter/*`, flowing `chapters/*` (no forced page breaks between chapters), and `backmatter/*`.
- `preamble/`: `fonts.tex`, `layout.tex`, `headings.tex`, `bibliography.tex`, `floats.tex`, `environments.tex`.
- `frontmatter/`: `titlepage.tex`, `toc.tex`, `lists.tex` (list of figures and list of tables), `abbreviations.tex`.
- `chapters/`: active 6-chapter essay outline (`01-introduction.tex` through `06-conclusion.tex`). Adding or renaming a chapter requires updating `chapters/` and the `\input` lines in `main.tex`.
- `backmatter/`: `bibliography.tex`, `appendices.tex` (list of appendices and appendix sections).
- `references.bib`: user-maintained bibliography file in the project root.
- `docs/REQUIREMENTS.md`: each requirement, the implementing file(s), and how to check it. Read it before changing `preamble/`.
- `docs/ASSUMPTIONS.md`: layout and implementation choices IU does not specify. `docs/HUMAN_CHECKLIST.md`: items requiring human visual or pre-submission checks.
- `tests/`: `citation-test.tex`, `test.bib`, `EXPECTED.md`, `ACTUAL.md`.

## Formatting rules for content

- At most three heading levels (`\section`, `\subsection`, `\subsubsection`), numbered `1`, `1.1`, `1.1.1` (no trailing period on level 1). Only text chapters are numbered; lists, abbreviations, bibliography, list of appendices, and appendices are unnumbered and listed in the table of contents (the title page and table of contents itself are excluded). Use `\appendixsection{Title}` (from `preamble/environments.tex`) for each appendix so it renders as `Appendix A: Title` and is added to both the TOC and List of appendices.
- No underlining; italics (`\emph{...}`) sparingly. Footnotes are short, start with a capital letter, and end with a period.
- Inline quotes of up to 40 words use `\enquote{...}` (a nested `\enquote` for a quote within a quote), with `\parencite` after the closing quote and before the final period. Longer quotes use the `quote` environment with no quotation marks and `\parencite` after the final period.
- Figures and tables: `\caption{...}` above (`Fig. N Title`, `Tab. N Title`), `Source:` line below via the macros in `preamble/floats.tex`: `\sourceown`, `\sourceadapted[loc]{key}`, `\sourceadaptedchanges[loc]{key}`, `\sourceownbasedon[loc]{key}`, `\sourcescreenshot[loc]{key}`, `\sourceai{prompt}{tool}`, or `\sourceline{...}` (for personal communication without a `.bib` key). A figure or table you did not create (or based on another work) also needs a `references.bib` entry cited by key; self-created ones (`\sourceown`) do not.
- Do not change fonts, margins, spacing, page numbering, or heading formats without checking `docs/REQUIREMENTS.md`. Line spacing is `\onehalfspacing`; whether that matches Word's 1.5 is unverified (see `docs/HUMAN_CHECKLIST.md`).

## Essay structure (IU baseline; existing `chapters/*.tex` and approved Essay Structure take precedence)

12–15 pages of text; IU does not say whether bibliography and appendices count. Introduction about 20%, main body about 70%, conclusion about 10%. The introduction states the rationale, the aim and research question, the delimitation and definitions, and the structure. Each paragraph has a topic sentence, supporting points, and a transition. The conclusion summarizes the arguments, answers the research question, and introduces nothing new. The project's active chapter and subsection outline is already set up in `chapters/01-introduction.tex` through `06-conclusion.tex`.

## Boundaries

- Never invent or estimate a locator, bibliography data, or the content of a source.
- Do not edit entries in `references.bib` unless asked.
- Add a package only with a stated reason in `docs/ASSUMPTIONS.md`, loaded from a file in `preamble/`.
- Record any decision IU does not specify in `docs/ASSUMPTIONS.md`. Report a requirement as met only after the build output has been measured or inspected, list what cannot be verified in `docs/HUMAN_CHECKLIST.md`, and update `docs/REQUIREMENTS.md` and `tests/ACTUAL.md` if `preamble/` changes alter behavior.

## `references.bib` entries

The template cannot enforce these IU rules; they depend on how entries are written.

- Give the DOI when one exists. Otherwise give a URL only for publicly accessible sources. Omit the URL for a non-public source without a DOI and cite it as for print.
- For books, chapters in edited volumes, and journal articles, use the year of publication if dates differ.
- IU never requires retrieval dates, and the template suppresses them.
- Personal communication (interviews, notes, letters, emails, non-public internal documents) gets no entry and is cited in the text only (IU citation guidelines, section 2.2.4). An interview needs a word-for-word appendix transcript with name, date and location (or "by telephone"), and the interviewee's consent to being named, otherwise anonymized ("Expert A").

## Citations

Use `biblatex-apa` commands and cite only valid keys present in `references.bib` (never rename or invent keys; check `references.bib` directly, as source PDFs are not stored in this workspace and Zotero keys do not always match filenames). Do not cite course books, lecture slides, webinars, Wikipedia, or AI tools as literature sources, even if an entry exists in `references.bib` (use `\sourceai` only for AI-generated figures or tables).

- Single source: `\parencite[14]{key}` or `\textcite[14]{key}`. Do not write the author's name before `\textcite` or use `\textcite{key}'s`.
- Several sources: `\parencites[14]{key_a}[22]{key_b}`, `\textcites[14]{key_a}[22]{key_b}`, or `\parencite{key_a,key_b}` without locators. Order sources alphabetically by first-author surname (not by key)—noting `useprefix=true`, so prefixes like `von` sort as part of the surname (e.g., `von Berg` under `V`)—the same author chronologically, undated works first. The multi-argument forms keep the order you write, so order them yourself.
- Secondary citations (only when the original is inaccessible; the original gets no entry): `\parencite[Author, Year, as cited in][14]{key}` and `Author \parencite[Year, as cited in][14]{key}`. Add the original's pages after its year when known (`Year, pp.~577--578, as cited in`). Write original authors as `A \& B` inside parentheses, "A and B" outside, and "A et al." for three or more.

Locators:
- A statement drawn from a specific passage needs a locator. Omit it only when the whole work is meant: `\parencite{key}`. Take locators from the source itself; if the source is not available to you, use `\parencite[LOCATOR-MISSING]{key}`.
- Forms: `[14]`, `[14--16]` (always `--`), `[iv]`, `[pp.~12, 34]`, appendix `[p.~A-1]` or `[pp.~A-1--A-3]`, EPUB `[chap.~1.1]`, `[para.~4]` (very long chapters or advance-online articles without page numbers), audio time stamp `[5:09]`.
- `PDF-PAGE-14` (PDF page index, only when printed pagination is unavailable, e.g., `\parencite[PDF-PAGE-14]{key}`) and `LOCATOR-MISSING` are placeholders. `make check` flags them, and they must be resolved before submission.

Other sources:
- Paraphrase by default; quote only when the exact wording matters. Mark omissions with `\dots`, and use `[sic]`, `[emphasis added]`, and `[emphasis removed]` as needed. Non-English quotes stay in the original language, with the translation in a `\footnote`.
- Cite a multi-sentence paraphrase of one passage in its first sentence, and cite again if the source resumes in a new paragraph.
- Cite personal communication as plain parenthetical text with no key, for example `(A. Schmidt, director of X, personal interview on 20.02.2018, see Appendix A, p. 2)`.
- Figure and table sources use the `preamble/floats.tex` source-line macros, not `\parencite`.

## Project context

Follow the active chapter/subsection outline in `chapters/*.tex`. If the user provides or references an external Essay Structure or Master Research Prompt (not stored in this repository), use their latest user-approved versions as authoritative and ask for them instead of reconstructing them when needed for drafting or restructuring. Write in precise, formal academic English, do the task requested, and avoid repetition and unrelated material.
