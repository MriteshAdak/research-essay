# Expected Test Output (`tests/citation-test.tex`)

Written before the first build. This file remains unchanged after the first build; observed results are recorded in `tests/ACTUAL.md`.

| Test Item | Input Command / Element | Expected Output |
|---|---|---|
| 1a | `\parencite[14]{testa}` | `(Albrecht, 2020, p. 14)` |
| 1b | `\parencite[14-16]{testa}` | `(Albrecht, 2020, pp. 14–16)` (or hyphen `14-16`, exact dash normalization unknown) |
| 1c | `\parencite[14--16]{testa}` | `(Albrecht, 2020, pp. 14–16)` |
| 2a | `\parencite[iv]{testa}` | `(Albrecht, 2020, p. iv)` |
| 2b | `\parencite[p.~A-1]{testa}` | `(Albrecht, 2020, p. A-1)` (single `p.` prefix) |
| 2c | `\parencite[pp.~A-1--A-3]{testa}` | `(Albrecht, 2020, pp. A-1–A-3)` or `(Albrecht, 2020, pp. A-1--A-3)` (single `pp.` prefix; dash style `unknown`) |
| 3a | `\textcite[14]{testa}` | `Albrecht (2020, p. 14)` |
| 3b | `\parencite[50]{twoauth}` | `(Becker & Weber, 2021, p. 50)` |
| 3c | `\parencite[8]{klein2020}` | `(Klein et al., 2020, p. 8)` |
| 3d | `\parencite[12]{vonprefix}` | `(von Berg, 2022, p. 12)` |
| 3e | `\textcite[12]{vonprefix}` | `von Berg (2022, p. 12)` |
| 3f | `\parencite{onlinesource}` | `(Ziegler, 2024)` (and no retrieval date in reference list) |
| 3g | `\parencite[45]{edchapter}` | `(Meyer, 2021, p. 45)` |
| 4a | `\parencite[Miller, 2018, as cited in][14]{uploaded2023}` | `(Miller, 2018, as cited in Richter, 2023, p. 14)` |
| 4b | `Miller \parencite[2018, as cited in][14]{uploaded2023}` | `Miller (2018, as cited in Richter, 2023, p. 14)` |
| 4c | `\parencite[Miller, 2018, as cited in][LOCATOR-MISSING]{uploaded2023}` | `(Miller, 2018, as cited in Richter, 2023, LOCATOR-MISSING)` |
| 5a | `\parencite{testb,testa}` | `(Albrecht, 2020; Bauer, 2021)` (sorted alphabetically by author, semicolon separated) |
| 5b | `\parencites[14]{testb}[22]{testa}` | Written order preserved (`Bauer` before `Albrecht`) with per-source locators `p. 14` and `p. 22`; exact punctuation and parenthesis layout `unknown` |
| 5c | `\textcites[14]{testb}[22]{testa}` | Written order preserved (`Bauer` before `Albrecht`) with per-source locators `p. 14` and `p. 22`; exact punctuation and parenthesis layout `unknown` |
| 6a | `\parencite[LOCATOR-MISSING]{testa}` | `(Albrecht, 2020, LOCATOR-MISSING)` |
| 6b | `\parencite[PDF-PAGE-14]{testa}` | `(Albrecht, 2020, PDF-PAGE-14)` |
| 6c | `\parencite[para.~4]{testa}` | `(Albrecht, 2020, para. 4)` |
| 7 | `\cite[8]{klein2020}` | `Klein et al., 2020, p. 8` (exact punctuation/comma behavior `unknown`) |
| 8a | Inline quote (<=40 words) | Double quotation marks around quote, followed by `(Albrecht, 2020, p. 14)` |
| 8b | Block quote (>40 words) | Indented `1.27 cm` on the left only, no right indent, no quotation marks |
| 9a | Figure 1 + `\sourceown`, `\sourceadapted`, `\sourceadaptedchanges` | `Fig. 1 Sample conceptual architecture diagram` above; `Source: Own representation.`, `Source: Adapted from Klein et al., 2020, p. 8.`, `Source: Adapted (with changes) from Becker & Weber, 2021, p. 10.` below in 10 pt |
| 9b | Table 1 + `\sourceownbasedon`, `\sourcescreenshot`, `\sourceai` | `Tab. 1 Summary of test entries and source-line variants` above; `Source: Own representation based on Meyer, 2021, p. 45.`, `Source: From Ziegler, 2024 (screenshot).`, `Source: Generated using the prompt “Generate a test summary table” by Fictive LLM.` below in 10 pt |
| 10 | Footnote | Centered/bottom-of-page footnote in 10 pt Arial, justified |
| 11 | Optional components & pagination | Title page `I` (hidden), TOC `II`, LOF (`Fig. 1`), LOT (`Tab. 1`), Abbreviations in Roman numerals; Text starting at `1`; Bibliography (sorted with `von Berg` under `V`, no retrieval dates, `1.27 cm` hanging indent, wrapped long URL); List of appendices (`Appendix A: ...`, `Appendix B: ...`); Appendices A and B in continuous Arabic numbering |
| 12 | Size and spacing log lines | `TEST-FSIZE[BODY]: 11`, `TEST-FSIZE[H1]: 12`, `TEST-FSIZE[H2]: 12`, `TEST-FSIZE[H3]: 12`, `TEST-FSIZE[FOOTNOTE]: 10`, and `TEST-BASELINESKIP[BODY]` printed (~`17pt` under `\onehalfspacing`, exact value `unknown`) |
