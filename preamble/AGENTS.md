# Template maintenance governance

Applies to template maintenance, preamble/, config.tex, frontmatter/, backmatter/, tests/, and references.bib curation. Follow the root AGENTS.md, including its restrictions on editing preamble/ and references.bib. Formatting follows IU's Guidelines for the Creation of a Research Essay via closest LaTeX equivalents to MS Word.

- Read docs/REQUIREMENTS.md before changing preamble/. Do not alter fonts, margins, spacing, page numbering, or heading formats without checking it.
- Add a package only with a stated reason in docs/ASSUMPTIONS.md, loaded from a file in preamble/.
- Record every decision IU does not specify in docs/ASSUMPTIONS.md.
- Report a requirement as met only after measuring or inspecting build output; list unverifiable items in docs/HUMAN_CHECKLIST.md.
- Update docs/REQUIREMENTS.md and tests/ACTUAL.md if preamble/ changes alter behavior. Do not edit tests/EXPECTED.md to match new results.

## Skill routing
- [Template maintenance](../skills/latex-template-maintenance/SKILL.md): template implementation, configuration, frontmatter, backmatter and template tests.
- [Academic formatting](../skills/academic-formatting/SKILL.md): formatting requirements and implementation checks.
- [Academic citations](../skills/academic-citations/SKILL.md): bibliography curation, citation behavior and source attribution.
- [LaTeX validation](../skills/latex-validation/SKILL.md): mandatory builds and checks after applicable changes, including preamble changes.

Read applicable skills before the relevant work; execute required checks after changes. Do not load unrelated skills.
