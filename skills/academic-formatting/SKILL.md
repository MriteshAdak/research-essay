---
name: academic-formatting
description: Apply academic and LaTeX formatting for headings,
  appendices, emphasis, footnotes, figures, tables, and citation
  typography.
---

# Academic Formatting

## General Formatting

- Use at most three heading levels (`\section`, `\subsection`,
  `\subsubsection`).
- Use `\appendixsection{Title}` for appendices.
- No underlining; use italics (`\emph{...}`) sparingly,
  except where explicitly required by citation typography.
- Footnotes must be short, start with a capital letter,
  and end with a period.

## Citation Typography

Follow the citation typography requirements defined in
[template-formatting.md](references/template-formatting.md).

Citation typography must be implemented centrally in the
LaTeX template. Do not manually style individual citations
within chapter files.

Preserve citation semantics, punctuation, author names,
publication years, and locators.

## Figures and Tables

Place `\caption{...}` above (Fig. N Title, Tab. N Title)
and Source: below using `preamble/floats.tex` macros
(never `\parencite`):

- `\sourceown`
- `\sourceadapted[loc]{key}`
- `\sourceadaptedchanges[loc]{key}`
- `\sourceownbasedon[loc]{key}`
- `\sourcescreenshot[loc]{key}`
- `\sourceai{prompt}{tool}`
- `\sourceline{...}` (for personal communication
  without a .bib key)

Any non-original figure/table needs a `references.bib`
entry.

Do not edit the preamble or bibliography unless explicitly
asked. If a required bibliography entry is absent, report
it rather than inventing or silently adding it.

## Reference Documents

Read [template-formatting.md](references/template-formatting.md)
when changing or assessing:

- Heading numbering
- Document components
- Appendix behavior
- Chapter flow
- Line spacing
- Page length
- Citation typography

## Conditional Dependencies

- Use [academic-citations](../academic-citations/SKILL.md)
  when source claims, locators, quotation conventions,
  or literature attribution are involved.
- Use [latex-template-maintenance](../latex-template-maintenance/SKILL.md)
  when changing the underlying template rather than
  document content.
- Use [latex-validation](../latex-validation/SKILL.md)
  for applicable edits, compilation, and verification
  of rendered formatting.