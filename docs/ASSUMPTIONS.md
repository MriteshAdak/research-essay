# Assumptions and Word-Like Defaults

## Choices Not Taken from IU's Guidelines

IU's guidelines do not specify the points below; the template adopts these defaults:

1. **Bold headings:** Headings are bold across all three levels (`12pt`, `\bfseries`), whereas IU specifies only Arial 12 pt.
2. **10 pt source lines under figures and tables:** Source lines below floats use `10pt` (`\footnotesize`), whereas IU gives no font size for source lines.
3. **Plain main-heading numbering (`1`, `1.1`, `1.1.1`):** Heading numbers render without a trailing period after the level-1 number. IU's research essay guidelines write the example as "1. Main heading", while IU's citation guidelines use "1 Introduction" for their own headings; the plain form was chosen by the user.

## Word-Like Defaults and Implementation Choices

Decisions not explicitly prescribed in `essay-writing-plan.md` are recorded here.

1. **Extra packages beyond Section 3:** Loads `fontspec`, `babel`, `biblatex` (with `biblatex-apa`), `csquotes`, `geometry`, `setspace`, `titlesec`, `caption`, `graphicx`, and core LaTeX. `graphicx` was added to `preamble/floats.tex` to render the title-page logo (`assets/IU logo.png`) and any future figure images. `hyperref` remains unloaded.
2. **URL font style (`\urlstyle{same}`):** Set in `preamble/bibliography.tex` so URLs in the bibliography render in Arial rather than a monospace fallback font (matching MS Word behavior).
3. **Footnote size and spacing:** `\footnotesize` is redefined in `preamble/layout.tex` to `10pt` with `12pt` baselineskip (`\@setfontsize\footnotesize\@xpt{12}`). `setspace` renders footnotes single-spaced, matching MS Word's default footnote spacing while keeping body text and bibliography at 1.5 spacing.
4. **1.5 line spacing equivalence:** Implemented via `setspace`'s `\onehalfspacing` (`\setstretch{1.25}` for 11 pt base font, giving `\baselineskip` around `17pt` vs `13.6pt` single). MS Word's "1.5 lines" uses a font-metrics multiplier (`1.5 * single line height`), which differs slightly in exact baseline-to-baseline distance; visual equivalence is listed in `docs/HUMAN_CHECKLIST.md`.
5. **Paragraph spacing (`\parskip=6pt`):** Set directly via `\setlength{\parindent}{0pt}` and `\setlength{\parskip}{6pt}` in `preamble/layout.tex` instead of loading an extra `parskip` package.
6. **Heading level 1 formatting (`1`, `1.1`, `1.1.1`):** Implemented in `preamble/headings.tex` via `\titleformat{\section}{...}{\thesection}{0.6em}{}` with no trailing period, keeping `\thesection` as `\arabic{section}` so all heading levels and the TOC match the plain `1`, `1.1`, `1.1.1` format with `12pt` bold (`14.4pt` baselineskip).
7. **Title page layout:** Centers all elements locally on the title page only: the IU logo from `assets/IU logo.png` (configured via `\essaylogo` in `config.tex`) at the top, the title (`14pt` bold) and essay type (`12pt`) vertically centered between the logo and bottom metadata block, and centered metadata lines without label keys (`\coursename`, `\coursecode`, `\courseofstudy`, `\authorname`, `\matriculationnumber`, `\tutorname`, `\submissiondate`, plus `\extratitlepagefields`). No rules, colors, or underlines are used, and alignment on all subsequent pages remains unaffected.
8. **Component page breaks:** Front-matter components (`titlepage`, `toc`, `lists`, `abbreviations`) and back-matter components (`bibliography`, `list of appendices`, `appendices`) begin on fresh pages via `\clearpage`. Text-part chapters (`01-introduction` through `06-conclusion`) flow continuously without forced page breaks.
9. **Caption styling and LOF/LOT formatting:** Captions use `11pt` (`normalsize`) with bold label (`Fig. N` / `Tab. N`), `labelsep=space`, `position=top`. In `List of figures` and `List of tables`, `\l@figure` and `\l@table` use `0em` left indent and `4.2em` number width so `Fig. N` and `Tab. N` prefixes fit without overlapping titles.
10. **Source-line wording:** `\sourcescreenshot` formats as `From <citation> (screenshot).` and `\sourceai` formats as `Generated using the prompt “<prompt>” by <tool>.` using `csquotes`'s `\enquote`.
11. **Reference list alignment and URL wrapping:** `\bibfont` includes `\raggedright` for left-aligned entries as required, paired with `\bibhang=1.27cm`, `biburllcpenalty=7000`, `biburlucpenalty=8000`, `biburlnumpenalty=9000`, and `\emergencystretch=1.5em` to break long URLs cleanly without overflowing margins.
12. **`scripts/check.sh` scope:** Placeholder/locator marker checks (`LOCATOR-MISSING`, `PDF-PAGE-`, `[Placeholder`) scan essay `.tex` files (`main.tex`, `config.tex`, `preamble/`, `frontmatter/`, `chapters/`, `backmatter/`) and exclude `tests/` so intentional test markers in `tests/citation-test.tex` do not trigger false failures on `make check`. Hyphenation pattern warnings are scanned in both `build/*.log` and `build/test/*.log`.
13. **LaTeX `11pt` class size (`10.95pt`):** Standard LaTeX `article` with class option `11pt` defines `\normalsize` as `10.95pt` (`\magstephalf`), which is observed as `10.95` in `TEST-FSIZE[BODY]`. Kept as standard `article` `11pt` per Section 3 rather than overriding `11.0pt` explicitly.
