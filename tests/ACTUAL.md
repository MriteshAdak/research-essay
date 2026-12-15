# Observed Test Output (`tests/ACTUAL.md`)

Recorded after running `make preflight`, `make test`, `make`, `make check`, `pdfinfo`, `pdffonts`, `pdftotext -layout`, `pdftotext -bbox-layout`, and `pdftoppm` inspection on `build/test/citation-test.pdf`.

## VERIFY Items (Sections 4 and 5)

| Item | Expected | Observed | Status |
|---|---|---|---|
| Footnotes Arial 10 pt, justified | `10` pt Arial, justified across full text width | `TEST-FSIZE[FOOTNOTE]: 10` in `build/test/citation-test.log`; `pdffonts` shows Arial embedded; `pdftotext -bbox-layout` page 7 shows footnote line 1 spanning `xMin=74.63` to `xMax=538.51` (`yMin=765.95`, line 2 `yMin=777.91`, ~12 pt single-spaced) | PASS |
| `useprefix=true` ("von" prefix) | Sorted under `V` and cited with `von` prefix | In-text: `(von Berg, 2022, p. 12)` and `von Berg (2022, p. 12)`. Reference list on page 3 orders `von Berg, F. (2022)` between `Richter, J. (2023)` and `Ziegler, H. (2024, May 10)` | PASS |
| `sortcites=true` vs multi-argument forms | `\parencite{testb,testa}` sorts alphabetically; `\parencites` / `\textcites` keep written order | `\parencite{testb,testa}` -> `(Albrecht, 2020; Bauer, 2021)`; `\parencites[14]{testb}[22]{testa}` -> `(Bauer, 2021, p. 14; Albrecht, 2020, p. 22)`; `\textcites[14]{testb}[22]{testa}` -> `Bauer (2021, p. 14) and Albrecht (2020, p. 22)` | PASS |
| Retrieval/access dates suppressed | `urldate` on `onlinesource` (`2025-11-15`) not printed | Reference list entry for `Ziegler, H. (2024, May 10)` omits any retrieval/access date and prints only the URL | PASS |
| Bibliography hanging indent 1.27 cm | Wrapped lines indented 1.27 cm (`~36 pt`) relative to first line (`56.69 pt`) | `pdftotext -bbox-layout` page 8: first lines at `xMin=56.69 pt`, continuation lines at `xMin=92.69 pt` (`92.69 - 56.69 = 36.00 pt = 1.270 cm`) | PASS |
| Long URLs line breaking | Long URL wraps within right margin (`538.58 pt`) | `onlinesource` URL wraps across two lines (`xMin=92.69`, `xMax=537.56 pt < 538.58 pt`) with no overfull margin overflow | PASS |
| In-text citation typography | Parenthetical citations italic and `\small`; narrative citations retain normal author names and style only year/locators; bibliography/source lines unchanged | `pdffonts` shows Arial Italic embedded; parenthetical words such as `(Albrecht, 2020, p. 14)` render at ~9.325 pt text-height vs body 10.232 pt; narrative `Albrecht` remains normal while `(2020, p. 14)` is italic/small; bibliography entries and figure source lines retain normal/non-citation typography | PASS |

## Test Suite Items (`tests/citation-test.tex`)

| Test Item | Input | Expected (`tests/EXPECTED.md`) | Observed (`build/test/citation-test.pdf` / `.log`) | Status |
|---|---|---|---|---|
| 1a | `\parencite[14]{testa}` | `(Albrecht, 2020, p. 14)` | `(Albrecht, 2020, p. 14)` | PASS |
| 1b | `\parencite[14-16]{testa}` | `(Albrecht, 2020, pp. 14–16)` (or hyphen, unknown) | `(Albrecht, 2020, pp. 14–16)` (normalized to en-dash) | PASS |
| 1c | `\parencite[14--16]{testa}` | `(Albrecht, 2020, pp. 14–16)` | `(Albrecht, 2020, pp. 14–16)` | PASS |
| 2a | `\parencite[iv]{testa}` | `(Albrecht, 2020, p. iv)` | `(Albrecht, 2020, p. iv)` | PASS |
| 2b | `\parencite[p.~A-1]{testa}` | `(Albrecht, 2020, p. A-1)` | `(Albrecht, 2020, p. A-1)` | PASS |
| 2c | `\parencite[pp.~A-1--A-3]{testa}` | Single `pp.` prefix (dash style `unknown`) | `(Albrecht, 2020, pp. A-1–A-3)` (en-dash between A-1 and A-3) | PASS |
| 3a | `\textcite[14]{testa}` | `Albrecht (2020, p. 14)` | `Albrecht (2020, p. 14)` | PASS |
| 3b | `\parencite[50]{twoauth}` | `(Becker & Weber, 2021, p. 50)` | `(Becker & Weber, 2021, p. 50)` | PASS |
| 3c | `\parencite[8]{klein2020}` | `(Klein et al., 2020, p. 8)` | `(Klein et al., 2020, p. 8)` | PASS |
| 3d | `\parencite[12]{vonprefix}` | `(von Berg, 2022, p. 12)` | `(von Berg, 2022, p. 12)` | PASS |
| 3e | `\textcite[12]{vonprefix}` | `von Berg (2022, p. 12)` | `von Berg (2022, p. 12)` | PASS |
| 3f | `\parencite{onlinesource}` | `(Ziegler, 2024)` (no retrieval date in ref list) | `(Ziegler, 2024)`; no retrieval date in Bibliography | PASS |
| 3g | `\parencite[45]{edchapter}` | `(Meyer, 2021, p. 45)` | `(Meyer, 2021, p. 45)` | PASS |
| 4a | `\parencite[Miller, 2018, as cited in][14]{uploaded2023}` | `(Miller, 2018, as cited in Richter, 2023, p. 14)` | `(Miller, 2018, as cited in Richter, 2023, p. 14)` | PASS |
| 4b | `Miller \parencite[2018, as cited in][14]{uploaded2023}` | `Miller (2018, as cited in Richter, 2023, p. 14)` | `Miller (2018, as cited in Richter, 2023, p. 14)` | PASS |
| 4c | `\parencite[Miller, 2018, as cited in][LOCATOR-MISSING]{uploaded2023}` | `(Miller, 2018, as cited in Richter, 2023, LOCATOR-MISSING)` | `(Miller, 2018, as cited in Richter, 2023, LOCATOR-MISSING)` | PASS |
| 5a | `\parencite{testb,testa}` | `(Albrecht, 2020; Bauer, 2021)` | `(Albrecht, 2020; Bauer, 2021)` | PASS |
| 5b | `\parencites[14]{testb}[22]{testa}` | Written order (`Bauer` before `Albrecht`) with per-source locators; punctuation `unknown` | `(Bauer, 2021, p. 14; Albrecht, 2020, p. 22)` | PASS |
| 5c | `\textcites[14]{testb}[22]{testa}` | Written order (`Bauer` before `Albrecht`) with per-source locators; punctuation `unknown` | `Bauer (2021, p. 14) and Albrecht (2020, p. 22)` | PASS |
| 6a | `\parencite[LOCATOR-MISSING]{testa}` | `(Albrecht, 2020, LOCATOR-MISSING)` | `(Albrecht, 2020, LOCATOR-MISSING)` | PASS |
| 6b | `\parencite[PDF-PAGE-14]{testa}` | `(Albrecht, 2020, PDF-PAGE-14)` | `(Albrecht, 2020, PDF-PAGE-14)` | PASS |
| 6c | `\parencite[para.~4]{testa}` | `(Albrecht, 2020, para. 4)` | `(Albrecht, 2020, para. 4)` | PASS |
| 7 | `\cite[8]{klein2020}` | `Klein et al., 2020, p. 8` (exact punctuation `unknown`) | `Klein et al., 2020, p. 8` (note: two-author `\cite[10]{twoauth}` uses `and`, e.g., `Becker and Weber, 2021, p. 10`) | PASS |
| 8a | Inline quote (<=40 words) | Double quotes around quote + `(Albrecht, 2020, p. 14)` | `“modular templates separate formatting rules from essay prose so authors can revise content safely” (Albrecht, 2020, p. 14)` | PASS |
| 8b | Block quote (>40 words) | 1.27 cm left indent, 0 right indent, no quotes | `pdftotext -bbox-layout` page 7: `xMin=92.69 pt` (`36.00 pt = 1.270 cm` indent), `xMax=538.52 pt` (flush right margin), no quotation marks | PASS |
| 9a | Figure 1 + `\sourceown`, `\sourceadapted`, `\sourceadaptedchanges` | `Fig. 1 Sample conceptual architecture diagram` above; 10 pt `Source:` lines below | Rendered above box (`Fig. 1 Sample conceptual architecture diagram`), followed by `Source: Own representation.`, `Source: Adapted from Klein et al., 2020, p. 8.`, `Source: Adapted (with changes) from Becker and Weber, 2021, p. 10.` | PASS |
| 9b | Table 1 + `\sourceownbasedon`, `\sourcescreenshot`, `\sourceai` | `Tab. 1 Summary of test entries and source-line variants` above; 10 pt `Source:` lines below | Rendered above table (`Tab. 1 Summary of test entries and source-line variants`), followed by `Source: Own representation based on Meyer, 2021, p. 45.`, `Source: From Ziegler, 2024 (screenshot).`, `Source: Generated using the prompt “Generate a test summary table” by Fictive LLM.` | PASS |
| 10 | Footnote | 10 pt Arial, justified | `TEST-FSIZE[FOOTNOTE]: 10`; rendered at bottom of Arabic page 2 (PDF page 7), justified (`xMax=538.51 pt`) | PASS |
| 11 | Optional components & pagination | Title `I` (hidden), TOC `II`, LOF `III` (`Fig. 1`), LOT `IV` (`Tab. 1`), Abbrev `V`, Text `1..2`, Bib `3`, LOA `4`, Appendices A & B `5` | Observed exact page sequence (`II`, `III`, `IV`, `V`, `1`, `2`, `3`, `4`, `5`), title page unnumbered, TOC excludes title page and self, LOF shows `Fig. 1`, LOT shows `Tab. 1`, LOA shows `Appendix A` and `Appendix B` | PASS |
| 12 | Size and spacing log lines | Body `11`, H1/H2/H3 `12`, Footnote `10`, `\baselineskip` logged (`unknown`) | `TEST-FSIZE[BODY]: 10.95` (LaTeX 11pt `\magstephalf`), `TEST-FSIZE[H1]: 12`, `TEST-FSIZE[H2]: 12`, `TEST-FSIZE[H3]: 12`, `TEST-FSIZE[FOOTNOTE]: 10`, `TEST-BASELINESKIP[BODY]: 16.49677pt` (Word 1.5-line equivalence `NOT VERIFIED`) | PASS (sizes) / NOT VERIFIED (Word 1.5 equivalence) |
| Headings | `1`, `1.1`, `1.1.1` (no period after level 1) | `1 Citation and Formatting Tests`, `1.1 Citation Forms`, `1.1.1 Quotes, Floats, and Footnotes` | Observed plain `1` without trailing dot in `build/test/citation-test.pdf` (Arabic p. 1) and `1 Introduction`–`6 Conclusion` in `build/main.pdf` | PASS |
