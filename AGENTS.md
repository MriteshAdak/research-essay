# AGENTS.md

LaTeX project for a Master's research essay at IU International University of Applied Sciences (`XeLaTeX` / `TeX Live 2025/dev`, `biber 2.20`, `Arial`). Citations follow IU's "General Citation Guidelines" (APA 7 with IU-specific rules).

## Research Scope

- **Research question:** Which methods can organizations use to securely manage external identities throughout their lifecycle in corporate IT systems?
- **Objective:** Investigate and critically evaluate methods for securely managing external human and external machine identities throughout their lifecycles in corporate IT environments—assessing security contributions, applicability, limitations, and integration into a coherent lifecycle-management approach.
- **Scope boundaries:** Focus exclusively on external human and external machine identities in third-party relationships and their access to corporate IT systems. Do not make internal identities a separate topic or parallel comparison; mention them only where needed to explain an interaction, dependency, or distinction. Cover methods, technologies, standards, and governance across the full lifecycle (onboarding/provisioning through monitoring, lifecycle changes, and termination), comparing shared principles and differences between external human and machine identities.
- **Target length & structure:** 5,000–6,000 words total (~20% introduction, ~70% main body, ~10% conclusion). Follow the active 6-chapter outline in `chapters/01-introduction.tex` through `06-conclusion.tex`.

## Workspace & Commands

Run commands from the project root. For template, `preamble/`, `config.tex`, `tests/`, or `references.bib` maintenance rules, read `preamble/AGENTS.md`.

- **Sources & notes:** Read extracted literature from `sources/text/<bibkey>.txt` (indexed in `sources/MANIFEST.md`) and subsection evidence notes from `notes/`. Do not read or expect PDFs inside `chapters/`.
- **Prose files:** Edit `chapters/01-introduction.tex` through `06-conclusion.tex`. Adding or renaming a chapter requires updating `\input` lines in `main.tex`.
- `make` (or `make pdf`): Runs `xelatex`, `biber`, `xelatex`, `xelatex` into `build/main.pdf`.
- `make check`: Runs `scripts/check.sh` to flag `LOCATOR-MISSING`, `PDF-PAGE-`, `[Placeholder`, undefined citations/references, and `"No hyphenation patterns"`. Run `make` and `make check` after editing `chapters/`, `frontmatter/`, `backmatter/`, `config.tex`, or `references.bib`.
- A non-zero `make check` exit is expected while placeholders remain; explicitly list any remaining `[LOCATOR-MISSING]` or `[PDF-PAGE-N]` markers in your final response.

## Boundaries & Style

- Never invent or estimate a locator, bibliography entry, or source claim.
- Do not edit `references.bib` or `preamble/` unless explicitly asked.
- Write in precise, formal academic English; avoid repetition and off-scope material.
- Structure each paragraph with a topic sentence, supporting points, and a transition. The conclusion summarizes arguments, answers the research question, and introduces nothing new.

## Formatting & Quotations

- Use at most three heading levels (`\section`, `\subsection`, `\subsubsection`). Use `\appendixsection{Title}` for appendices.
- No underlining; use italics (`\emph{...}`) sparingly. Footnotes must be short, start with a capital letter, and end with a period.
- **Quotations:** Paraphrase by default; quote only when exact wording matters.
  - Up to 40 words: inline `\enquote{...}` (nested `\enquote` for inner quotes), with `\parencite` after the closing quote and before the final period.
  - Over 40 words: `quote` environment, no quotation marks, `\parencite` after the final period.
  - Mark omissions with `\dots`; use `[sic]`, `[emphasis added]`, and `[emphasis removed]` as needed. Keep non-English quotes in the original language with a `\footnote` translation.
- **Figures & tables:** Place `\caption{...}` above (`Fig. N Title`, `Tab. N Title`) and `Source:` below using `preamble/floats.tex` macros (never `\parencite`): `\sourceown`, `\sourceadapted[loc]{key}`, `\sourceadaptedchanges[loc]{key}`, `\sourceownbasedon[loc]{key}`, `\sourcescreenshot[loc]{key}`, `\sourceai{prompt}{tool}`, or `\sourceline{...}` (for personal communication without a `.bib` key). Any non-original figure/table needs a `references.bib` entry.

## Citations (`biblatex-apa`)

Cite only valid keys present in `references.bib` (filenames in `sources/text/` match these keys; never rename or invent keys). Never cite course books, lecture slides, webinars, Wikipedia, or AI tools as literature sources (use `\sourceai` only for AI-generated figures/tables).

- **Single source:** `\parencite[14]{key}` or `\textcite[14]{key}`. Never write the author's name before `\textcite` or use `\textcite{key}'s`.
- **Multiple sources:** `\parencites[14]{key_a}[22]{key_b}`, `\textcites[14]{key_a}[22]{key_b}`, or `\parencite{key_a,key_b}` (without locators). Sort alphabetically by first-author surname (`useprefix=true`, so `von Berg` sorts under `V`), same author chronologically, undated works first. Order multi-argument commands manually.
- **Secondary citations** (only if the original is inaccessible; no `.bib` entry for the original): `\parencite[Author, Year, as cited in][14]{key}` or `Author \parencite[Year, as cited in][14]{key}`. Add original pages after the year when known (`Year, pp.~577--578, as cited in`). Format original authors as `A \& B` inside parentheses, "A and B" outside, and "A et al." for three or more.
- **Locators:** Required for any statement drawn from a specific passage; omit only when citing a whole work (`\parencite{key}`). Take printed page numbers from headers/footers in `sources/text/<bibkey>.txt` (or RFC `[Page N]` / section numbers).
  - Forms: `[14]`, `[14--16]` (always `--`), `[iv]`, `[pp.~12, 34]`, `[p.~A-1]`, `[pp.~A-1--A-3]`, `[chap.~1.1]`, `[para.~4]`, `[5:09]`.
  - Placeholders (flagged by `make check`, must be resolved before submission): `[PDF-PAGE-14]` (from the `=== PDF-PAGE-N ===` marker only when printed pagination is unavailable) and `[LOCATOR-MISSING]` (no verifiable locator).
- **Multi-sentence paraphrases:** Cite in the first sentence; cite again if the same source resumes in a new paragraph.
- **Personal communication:** Cite as plain parenthetical text with no `.bib` key, e.g., `(A. Schmidt, director of X, personal interview on 20.02.2018, see Appendix A, p. 2)`.