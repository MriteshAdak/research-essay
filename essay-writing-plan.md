# Agent brief: LaTeX skeleton for an IU Master's research essay

## Purpose

Build a modular LaTeX project skeleton with placeholder text for a Master's research essay at IU International University of Applied Sciences. The formatting and citation rules come from IU's "Guidelines for the Creation of a Research Essay" and "General Citation Guidelines" (APA 7 with IU-specific rules). IU's guidelines assume MS Word, so each rule is implemented through its closest LaTeX equivalent.

The essay text is written in a separate tool and pasted into the chapter files. That text contains biblatex citation commands in specific forms (listed in section 8), so the template and its tests are built around rendering those forms correctly.

**Scope:** template structure, formatting, bibliography configuration, build scripts and tests. Essay content and bibliography entries are supplied by the user: the user places `references.bib` in the project root, and the tests use their own fictive entries in `tests/test.bib`.

**Working conventions**
- The current working directory is the project root; section 2 lists its contents. All commands, `\input` paths and Makefile targets run from the root and use root-relative paths (`preamble/...`, `build/...`).
- The environment is prepared by the user (section 1). Work with what is installed and report anything missing.
- Where a decision is not specified here, choose the simplest Word-like default and record it in `docs/ASSUMPTIONS.md`.
- Items marked **VERIFY** are confirmed by building and measuring, and reported as observed.
- A requirement is reported as met only after the build output has been measured or inspected. A requirement that cannot be met is reported as such in the final report.

## 0. Order of work

1. Create and run `scripts/preflight.sh`. If it fails, stop and report.
2. Create the project files (sections 2 to 7).
3. Write `tests/test.bib`, `tests/citation-test.tex` and `tests/EXPECTED.md` before the first build. `tests/EXPECTED.md` stays unchanged after the first build.
4. Run the builds and checks (section 8).
5. Record observed results in `tests/ACTUAL.md` and in the final report (section 10).

## 1. Environment (prepared by the user)

TeX Live 2024, `texlive-xetex`, `biber`, an installed Arial font, and the LaTeX packages `fontspec`, `babel`, `biblatex`, `biblatex-apa`, `csquotes`, `geometry`, `setspace`, `titlesec`, `caption`.

`scripts/preflight.sh` prints PASS or FAIL per item (WARN where stated) and exits non-zero on any FAIL:
- `xelatex --version`, `biber --version`
- `fc-list | grep -i arial` returns at least one match
- `kpsewhich` finds each of: `fontspec.sty babel.sty american.ldf geometry.sty setspace.sty titlesec.sty csquotes.sty caption.sty biblatex.sty apa.cbx apa.bbx`
- WARN only: `pdfinfo`, `pdffonts`, `pdftotext`, `pdftoppm`

After every build, the logs are scanned for "No hyphenation patterns", which indicates missing language patterns.

## 2. Project layout (contents of the project root)

```
./
  main.tex
  config.tex                 % metadata, flags, macros; the file a user edits for settings
  references.bib             % provided by the user
  preamble/
    fonts.tex                % engine + Arial (font name comes from config.tex)
    layout.tex               % page, margins, spacing, footnote size, page numbering style
    headings.tex             % heading levels, sizes, numbering depth
    bibliography.tex         % biblatex-apa configuration
    floats.tex               % Fig./Tab. captions + source-line macros
    environments.tex         % quote block, helper macros
  frontmatter/
    titlepage.tex
    toc.tex
    lists.tex                % list of figures, list of tables
    abbreviations.tex
  chapters/
    01-introduction.tex
    02-methodology.tex
    03-main-chapter-a.tex
    04-main-chapter-b.tex
    05-conclusion.tex
  backmatter/
    bibliography.tex         % \printbibliography
    appendices.tex           % list of appendices + appendix sections
  scripts/
    preflight.sh
    check.sh
  tests/
    citation-test.tex
    test.bib                 % fictive entries, each marked as fictive
    EXPECTED.md              % written before the first build
    ACTUAL.md                % observed results, written after the builds
  docs/
    REQUIREMENTS.md
    ASSUMPTIONS.md
    HUMAN_CHECKLIST.md       % items only a human can confirm (sections 5 and 9)
  Makefile
  README.md                  % build instructions; "Preparing references.bib" rules (section 5)
  .gitignore                 % build/, auxiliary files
```

Each `.tex` file starts with a short comment stating what it does and which requirement it implements. Each preamble file stays under about 80 lines. Adding a chapter takes one new file in `chapters/` and one `\input` line in `main.tex`.

**Load order in `main.tex`:** `\documentclass`, `\input{config}`, the `preamble/` files, `\begin{document}`. `config.tex` contains no package-dependent code.

## 3. Technical choices

- Class `article` with options `a4paper,11pt`. Engine XeLaTeX. Bibliography with biblatex and biber, style `apa`.
- Packages: `fontspec`, `babel`, `biblatex` (with `biblatex-apa`), `csquotes`, `geometry`, `setspace`, `titlesec`, `caption`, plus core LaTeX. Any additional package needs a stated reason in `docs/ASSUMPTIONS.md` and is loaded from a file in `preamble/`.
- Language: `\usepackage[american]{babel}`, with the language option set from a macro in `config.tex` so it can be switched to British.
- Chapters are included with `\input` so the text part flows without forced page breaks.

## 4. Requirements

| Requirement | Implementation |
|---|---|
| A4, margins 2 cm on all sides | `geometry`: `a4paper`, top/bottom/left/right = 2cm, default footer placement. |
| Body Arial 11 pt, justified, hyphenation | `fontspec` with Arial as main and sans font; class option 11pt; default LaTeX justification and hyphenation. The font name is one macro in `config.tex`. If Arial is not installed, compilation stops with an error. |
| Headings Arial 12 pt | All three levels 12 pt bold (bold is not an IU requirement; see "Choices not taken from IU's guidelines" below the table). |
| Line spacing 1.5 | `setspace`, `\onehalfspacing`. Applies to body text and bibliography. |
| Footnotes Arial 10 pt, justified | Footnote text set to 10 pt. **VERIFY** by logging the size (section 9). |
| Paragraphs: 6 pt after, no first-line indent | `\parindent=0pt`, `\parskip=6pt`. |
| No underlining, sparing italics | No underline macros. |
| Three heading levels: `1`, `1.1`, `1.1.1` | `\section`, `\subsection`, `\subsubsection`; `secnumdepth=3`, `tocdepth=3`; no period after the main-heading number (see "Choices not taken from IU's guidelines" below the table). |
| Only text-part chapters numbered | Text chapters are numbered. Lists, abbreviations, bibliography, list of appendices and appendices are unnumbered (`\section*` plus `\addcontentsline{toc}{section}{...}`) and appear in the table of contents. The title page and the table of contents themselves do not appear in it. |
| Page numbers centred at the bottom | Default `plain` page style, no headers. |
| Page numbering | The title page is page I and shows no number (`\thispagestyle{empty}`). Front matter uses `\pagenumbering{Roman}`: table of contents II, then III, IV, and so on. The text part starts with `\pagenumbering{arabic}` at 1. Arabic numbering continues through the bibliography, list of appendices and appendices. |
| Component order | Title page; table of contents; list of figures/tables (optional); abbreviations (optional); text part (introduction, main part, conclusion); bibliography; list of appendices (optional); appendices (optional). |
| Title page | At least these fields: title; type of thesis; course name; course of study; date; author's name; matriculation number; tutor's name. Values are placeholders in `config.tex` (for example `[Title of the essay]`). An empty `\extratitlepagefields` macro takes course-specific additions. |
| Component titles | "Table of contents", "List of figures", "List of tables", "List of abbreviations", "Bibliography", "List of appendices", each defined once in `config.tex`. |
| Figures and tables | Caption above, labelled `Fig. N Title` or `Tab. N Title` (`caption`: `name=Fig.` / `name=Tab.`, `labelsep=space`, `position=top`). A source line below reads `Source: ...` in 10 pt (the size is not an IU requirement; see "Choices not taken from IU's guidelines" below the table). Macros cover the IU wordings: own representation; adapted from; adapted (with changes) from; own representation based on; from (screenshot); generated using the prompt "..." by. Wordings that cite a source take a citation key and optional locator and print a short citation such as `Klein et al., 2020, p. 8`. Lists of figures and tables use the same labels. |
| Long quotes (more than 40 words) | `quote` environment indented 1.27 cm on the left only, with no right indent and no quotation marks. |
| Reference list | Alphabetical (biblatex-apa default sorting), left-aligned, hanging indent 1.27 cm, 1.5 spacing. |
| Appendices | Headings of the form `Appendix A: Title`, unnumbered, each also listed in the "List of appendices". The list uses the standard `\@starttoc` and `\addcontentsline` mechanism with a custom `loa` list. |

**Choices not taken from IU's guidelines.** `docs/ASSUMPTIONS.md` starts with these entries, each stating that IU does not specify the point:
- Headings are bold. IU specifies only Arial 12 pt.
- Source lines under figures and tables are 10 pt. IU gives no size.
- Heading numbers render as `1`, `1.1`, `1.1.1`, with no period after the main-heading number. IU's research essay guidelines write the example as "1. Main heading", while IU's citation guidelines use "1 Introduction" for their own headings; the plain form was chosen by the user.

## 5. Bibliography configuration (`preamble/bibliography.tex`)

- `\usepackage[style=apa, backend=biber, ...]{biblatex}`, loaded after `csquotes` and `babel`.
- `useprefix=true`, so name prefixes such as "von", "van" and "de" are part of the surname. **VERIFY** with a test entry.
- `sortcites=true`. It sorts the comma-separated keys inside a single command, for example `\parencite{b,a}`. Multi-argument forms such as `\parencites[14]{a}[22]{b}` and `\textcites[14]{a}[22]{b}` keep the order in which the keys are written; whoever writes those citations orders them alphabetically. **VERIFY** with the tests in section 8 and report the observed behaviour.
- Retrieval and access dates are never printed: `\AtEveryBibitem` clears `urlyear`, `urlmonth`, `urlday` (and `urldate` if needed). **VERIFY** with a test entry that contains `urldate`.
- Hanging indent: `\setlength{\bibhang}{1.27cm}`. **VERIFY** (section 9).
- Long URLs in justified text: biblatex's URL line-breaking penalties and `\emergencystretch`, where the installed biblatex version supports them. **VERIFY**.
- The resource file is `\addbibresource{\bibresource}`. `config.tex` defines `\providecommand{\bibresource}{references.bib}`; the test document defines `\newcommand{\bibresource}{tests/test.bib}` before `\input{config}`.
- `backmatter/bibliography.tex` calls `\printbibliography[heading=bibintoc, title={Bibliography}]` (unnumbered, listed in the table of contents).

### Rules for `references.bib` entries (user-supplied data, not enforced by the template)

IU's reference-list rules that depend on how entries are written, not on the template, are documented in `README.md` under "Preparing references.bib" and repeated as items in `docs/HUMAN_CHECKLIST.md`. The build does not check them.
- DOI or URL: give the DOI when one exists. If there is none, give the URL only for publicly accessible sources. For a source that is not publicly accessible (for example behind a password-protected database or eBook platform) and has no DOI, omit the URL and cite as for the print version.
- Dates: for books, chapters in edited volumes and journal articles, use the year of publication if different dates are encountered (an IU deviation from APA).
- Personal communication (interviews, conversation notes, letters, emails, internal documents not available to the public) is cited in the text only. It gets no `.bib` entry and no reference-list entry. IU's rules for interview transcripts and consent are in the citation guidelines, section 2.2.4.

## 6. `config.tex`

Settable macros use `\providecommand` so the test document can set them before loading the file.
- Title-page metadata macros (placeholders).
- Flags defined with `\newif`, default true so the skeleton shows every component: `\ifshowlistoffigures`, `\ifshowlistoftables`, `\ifshowabbreviations`, `\ifshowlistofappendices`, `\ifshowappendices`. A comment explains that components are switched off here.
- `\bibresource`, the language option, the font-name macro and the component titles.

## 7. Placeholder content

- `01-introduction.tex` has four subsections: Rationale; Aim and research question; Delimitation and definitions; Structure of the essay.
- `02-methodology.tex`, `03-main-chapter-a.tex` and `04-main-chapter-b.tex` carry generic names that are easy to rename. Chapter 3 contains one `\subsection` and one `\subsubsection` to show all three levels.
- `05-conclusion.tex`.
- Each file contains a heading, text in the form `[Placeholder: ...]`, and `%` comments with the IU guidance for that part (topic sentence, supporting points, transition; the conclusion introduces no new arguments). The comments state IU's proportions (around 20% introduction, 70% main body, 10% conclusion) and, for a 12–15 page text part, the resulting page budgets: introduction about 2.4–3 pages, main body about 8.4–10.5 pages, conclusion about 1.2–1.5 pages. The comments label the page figures as derived from IU's proportions and the 12–15 page length; IU states the percentages and the length, not the page figures.
- Citations and figures appear only in the test document.

## 8. Build, checks, tests

`Makefile` targets (no `latexmk` dependency; run from the project root; output in `build/`, test output in `build/test/`):
- `make` or `make pdf`: xelatex, biber, xelatex, xelatex. If `references.bib` is missing, it prints a clear message and stops.
- `make clean`; `make preflight`.
- `make check` (`scripts/check.sh`): lists (a) any `LOCATOR-MISSING`, `PDF-PAGE-` or `[Placeholder` in `.tex` files, (b) undefined citation and reference warnings in `.log` and `.blg`, (c) "No hyphenation patterns" warnings. It prints file and line and exits non-zero when it finds anything. On the unmodified skeleton it lists the `[Placeholder` lines and exits non-zero; this is the expected result.
- `make test`: builds `tests/citation-test.tex` with `tests/test.bib`, loading the real `preamble/` files. It does not need `references.bib`.

`tests/test.bib` holds fictive entries, each marked as fictive in a `note` or comment. It covers: a single author; two authors; three or more authors (with simple keys such as `testa`, `testb` for the sorting tests); an author with a "von" prefix; an online source with `urldate`; an edited-book chapter; and one entry that plays the role of an uploaded source citing another study.

`tests/citation-test.tex` exercises each item below, one clearly labelled line each, in running text. The items mirror the citation forms found in the essay text.

1. **Numeric locators and ranges:** `\parencite[14]{key}`; `\parencite[14-16]{key}`; `\parencite[14--16]{key}`.
2. **Roman and appendix locators:** `\parencite[iv]{key}` (biblatex-apa adds the page prefix to Roman numerals); `\parencite[p.~A-1]{key}` and `\parencite[pp.~A-1--A-3]{key}` (explicit appendix locators print a single `p.`/`pp.`).
3. **Narrative citation:** `\textcite[14]{key}`.
4. **Secondary citations:** parenthetical `\parencite[Author, Year, as cited in][14]{key}`; narrative `Author \parencite[Year, as cited in][14]{key}`; missing locator `\parencite[Author, Year, as cited in][LOCATOR-MISSING]{key}`.
5. **Multi-source citations, three separate tests:**
   - `\parencite{b,a}` with deliberately unsorted keys and no per-source locators;
   - `\parencites[14]{a}[22]{b}`;
   - `\textcites[14]{a}[22]{b}`.
6. **Text locators:** `\parencite[LOCATOR-MISSING]{key}`, `\parencite[PDF-PAGE-14]{key}`, `\parencite[para.~4]{key}`.
7. **Bare `\cite[8]{key}`**, used in source lines; its exact output is recorded.
8. An inline quote (40 words or fewer) and a block quote (more than 40 words).
9. One figure and one table, each with a caption and each of the source-line macros.
10. A footnote.
11. All optional front and back components switched on, including the list of appendices with two appendix sections.
12. **Size and spacing log lines:** `\typeout{...\f@size...}` (inside `\makeatletter`) in body text, in a heading of each level and in a footnote, plus `\typeout{\the\baselineskip}` in body text.

`tests/EXPECTED.md` has one entry per item with the expected output:
- `\parencite[14]{key}` gives `(Author, Year, p. 14)`; `[14--16]` gives `pp. 14–16`; `[iv]` gives `p. iv`; `[p.~A-1]` gives `p. A-1` with a single prefix; `[pp.~A-1--A-3]` gives a single `pp.` prefix (dash style unknown).
- `\textcite[14]{key}` gives `Author (Year, p. 14)`.
- Secondary parenthetical gives `(Author, Year, as cited in Citing-Author, Year, p. 14)`; narrative gives `Author (Year, as cited in Citing-Author, Year, p. 14)`; the missing-locator form shows the literal `LOCATOR-MISSING`.
- `\parencite{b,a}` gives alphabetical order (a before b) with semicolons.
- `\parencites[14]{a}[22]{b}` and `\textcites[14]{a}[22]{b}` preserve the written order and show per-source locators; exact punctuation and parenthesis layout are recorded as `unknown`.
- IU forms such as `(Smith, 2016, p. 519)`, `(Homburg & Krohmer, 2011, p. 50)`, `(Meffert et al., 2008, p. 98)`; captions `Fig. 1 Title` above and `Source: Own representation.` below.
- Outputs that cannot be predicted are written as `unknown`.

## 9. Verification methods

Each check is reported as PASS, FAIL or NOT VERIFIED:
- Page size: `pdfinfo` (A4 is about 595 x 842 pt).
- Fonts: `pdffonts` (Arial present and embedded).
- Page labels (no number on the title page; II, III in the front matter; Arabic 1 at the start of the text): `pdftotext -layout` per page, reading the footer line.
- Heading text and numbering (`1`, `1.1`, `1.1.1`; unnumbered components): `pdftotext`.
- Margins and the 1.27 cm hanging indent: coordinates from `pdftotext -bbox-layout` (2 cm is about 56.7 pt; 1.27 cm is about 36 pt).
- Font sizes (body 11, headings 12, footnotes 10): the `\f@size` log lines from test item 12.
- Rendered pages: `pdftoppm` images, inspected when the tool can view images; otherwise NOT VERIFIED.
- Line spacing 1.5 and paragraph spacing: the logged `\baselineskip` value is reported. Equivalence to Word's 1.5 is an assumption, reported as NOT VERIFIED.

Every NOT VERIFIED item is listed in `docs/HUMAN_CHECKLIST.md`, one line each, naming what to look at and where in the PDF.

`docs/HUMAN_CHECKLIST.md` also always contains these fixed items, whatever the build results:
- Bibliography data (section 5): each `references.bib` entry follows the DOI/URL rule and the year-of-publication rule, and personal communication has no entry.
- Submission format: IU's guidelines refer to the myCampus Turnitin guidelines for submission. Those were not available when this brief was written, so whether a LaTeX-generated PDF is accepted is not confirmed; check them before submitting.
- Anti-plagiarism pledge and affidavit: IU requires it to be submitted electronically via myCampus before the essay can be submitted.

## 10. Acceptance criteria and final report

Each criterion is reported as PASS, FAIL or NOT VERIFIED:
- `make preflight` and `make test` complete without errors.
- `make` completes without errors when `references.bib` is present. When it is absent, the full build is reported as NOT VERIFIED (no `references.bib`) and the missing-file message is confirmed.
- `make check` on the skeleton exits non-zero and lists only the `[Placeholder` lines, with no undefined-citation or hyphenation warnings.
- Page size A4; Arial in the PDF; page numbering as specified (uppercase Roman for the front matter, no number on the title page, Arabic from the text part through the appendices).
- Margins 2 cm; body 11 pt; headings 12 pt; footnotes 10 pt; justified with hyphenation; 6 pt paragraph spacing; spacing 1.5 per section 9.
- The table of contents lists everything except the title page and itself; unnumbered components carry no numbers; three heading levels render as `1`, `1.1`, `1.1.1`.
- No retrieval dates in the reference list; the "von" prefix is sorted and cited as part of the surname; hanging indent 1.27 cm.
- Only the packages in section 3 are used, and each addition has a stated reason.
- `README.md`, `docs/ASSUMPTIONS.md` and `docs/HUMAN_CHECKLIST.md` contain the entries specified in sections 4, 5 and 9.

The final report contains: (1) the file tree; (2) the acceptance table; (3) a table of every **VERIFY** item and every test item with expected versus observed output (observed output also in `tests/ACTUAL.md`); (4) every assumption (also in `docs/ASSUMPTIONS.md`); (5) everything that could not be verified, with the reason.

`docs/REQUIREMENTS.md` has one row per requirement in section 4, naming the file that implements it and how to check it.