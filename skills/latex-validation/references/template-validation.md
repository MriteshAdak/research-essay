# Template validation

- `make test`: Builds tests/citation-test.tex with tests/test.bib and the real config.tex, preamble/, frontmatter/, and backmatter/bibliography.tex into build/test/ (needs no references.bib).
- Do not edit tests/EXPECTED.md to match new results; record intentional test updates in tests/ACTUAL.md.
- Available additional commands: `make preflight`, `make clean`. No mandatory invocation is specified for these two commands; inspect their definitions before use when relevant.
- After changing preamble/, run `make test`, `make`, and `make check`.
- `make check` does not flag bracketed metadata placeholders in config.tex (e.g., [Title of the essay]); verify config.tex manually before final submission.
- Report a requirement as met only after measuring or inspecting build output; list unverifiable items in docs/HUMAN_CHECKLIST.md. Update docs/REQUIREMENTS.md and tests/ACTUAL.md if preamble/ changes alter behavior.
