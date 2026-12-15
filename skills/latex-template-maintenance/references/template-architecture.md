# Template architecture

- `config.tex`: All user settings, defined with `\providecommand` and containing no package-dependent code. Holds `\essaylanguage`, `\essayfont` (Arial), `\essaylogo` (assets/IU logo.png), `\bibresource`, the 6 component titles, 9 title-page metadata fields (`\essaytitle`, `\essaytype`, `\coursename`, `\coursecode`, `\courseofstudy`, `\authorname`, `\matriculationnumber`, `\tutorname`, `\submissiondate`) plus `\extratitlepagefields`, and visibility flags (`\ifshowlistoffigures`, `\ifshowlistoftables`, `\ifshowabbreviations`, `\ifshowlistofappendices`, `\ifshowappendices`). Disable unused optional components with `\show...false` (e.g., `\showlistoffiguresfalse`).
- `main.tex`: Loads config.tex, preamble/*, frontmatter/*, flowing chapters/* (no forced page breaks between chapters), and backmatter/*.
- `preamble/`: fonts.tex, layout.tex, headings.tex, bibliography.tex, floats.tex, environments.tex.
- `frontmatter/`: titlepage.tex, toc.tex, lists.tex, abbreviations.tex.
- `backmatter/`: bibliography.tex, appendices.tex.
- `docs/`: REQUIREMENTS.md (requirement-to-file mapping and checks), ASSUMPTIONS.md (decisions IU does not specify), HUMAN_CHECKLIST.md (visual/pre-submission checks).
- `tests/`: citation-test.tex, test.bib, EXPECTED.md, ACTUAL.md.

The source instructions do not name the six component-title macros; inspect config.tex rather than guessing their names.
