# IU citation rules (biblatex-apa)

Cite only valid keys present in `references.bib` (filenames in `sources/text/` match these keys; never rename or invent keys). Never cite course books, lecture slides, webinars, Wikipedia, or AI tools as literature sources (use \sourceai only for AI-generated figures/tables).

- **Single source:** `\parencite[14]{key}` or `\textcite[14]{key}`. Never write the author's name before `\textcite` or use `\textcite{key}'s`.
- **Multiple sources:** `\parencites[14]{key_a}[22]{key_b}`, `\textcites[14]{key_a}[22]{key_b}`, or `\parencite{key_a,key_b}` (without locators). Sort alphabetically by first-author surname (useprefix=true, so von Berg sorts under V), same author chronologically, undated works first. Order multi-argument commands manually.
- **Secondary citations** (only if original inaccessible; no .bib entry for original): `\parencite[Author, Year, as cited in][14]{key}` or `Author \parencite[Year, as cited in][14]{key}`. Add original pages after year when known (Year, pp.~577--578, as cited in). Format original authors as `A \& B` inside parentheses, "A and B" outside, and "A et al." for three or more.
- **Locators:** Required for any statement drawn from a specific passage; omit only when citing a whole work (`\parencite{key}`). Take printed page numbers from headers/footers in `sources/text/<bibkey>.txt` (or RFC [Page N] / section numbers).
- Forms: `[14]`, `[14--16]` (always --), `[iv]`, `[pp.~12, 34]`, `[p.~A-1]`, `[pp.~A-1--A-3]`, `[chap.~1.1]`, `[para.~4]`, `[5:09]`.
- Placeholders (flagged by make check, must be resolved before submission): `[PDF-PAGE-14]` (from the `=== PDF-PAGE-N ===` marker only when printed pagination is unavailable) and `[LOCATOR-MISSING]` (no verifiable locator).
- **Multi-sentence paraphrases:** Cite in the first sentence; cite again if the same source resumes in a new paragraph.
- **Personal communication:** Cite as plain parenthetical text with no .bib key, e.g., (A. Schmidt, director of X, personal interview on 20.02.2018, see Appendix A, p. 2).

## Quotations
- Paraphrase by default; quote only when exact wording matters.
- Up to 40 words: inline `\enquote{...}` (nested `\enquote` for inner quotes), with `\parencite` after the closing quote and before the final period.
- Over 40 words: quote environment, no quotation marks, `\parencite` after the final period.
- Mark omissions with `\dots`; use [sic], [emphasis added], and [emphasis removed] as needed. Keep non-English quotes in the original language with a `\footnote` translation.
