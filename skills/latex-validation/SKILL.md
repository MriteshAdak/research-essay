---
name: latex-validation
description: Compile, validate or troubleshoot the LaTeX project and run mandatory checks after applicable edits.
---

# LaTeX validation

Run from the project root. For template, preamble/, config.tex, frontmatter/, backmatter/, tests/, or references.bib maintenance, read `preamble/AGENTS.md`. Adding or renaming a chapter requires updating `\input` lines in `main.tex`.

- `make` (or `make pdf`): runs xelatex, biber, xelatex, xelatex into `build/main.pdf`.
- `make check`: runs `scripts/check.sh` to flag LOCATOR-MISSING, PDF-PAGE-, [Placeholder, undefined citations/references, and "No hyphenation patterns".
- Run `make` and `make check` after editing `chapters/`, `frontmatter/`, `backmatter/`, `config.tex`, or `references.bib`.
- A non-zero `make check` exit is expected while placeholders remain; explicitly list any remaining `[LOCATOR-MISSING]` or `[PDF-PAGE-N]` markers in your final response.

Report actual build/check results and unresolved issues. If checks cannot be executed, say so. Use [academic-citations](../academic-citations/SKILL.md) when resolving citation or locator problems; use [academic-formatting](../academic-formatting/SKILL.md) when resolving formatting problems. Do not fabricate fixes or change restricted files without authorization.

## Template and submission checks
Read [template-validation.md](references/template-validation.md) for template tests, preamble changes, or final submission checks. After changing preamble/, run `make test`, `make`, and `make check`. Before final submission, manually verify config.tex metadata. For fixes to template implementation, use [latex-template-maintenance](../latex-template-maintenance/SKILL.md).
