---
name: latex-template-maintenance
description: Maintain LaTeX template implementation, configuration, frontmatter, backmatter and template tests when a task changes their behavior or settings.
---

# LaTeX template maintenance

Before editing, read the root AGENTS.md and preamble/AGENTS.md. Respect the prohibition on editing preamble/ or references.bib unless explicitly asked. Read [template architecture](references/template-architecture.md) to locate the relevant components. Read docs/REQUIREMENTS.md before changing preamble/ and before changing fonts, margins, spacing, page numbering or heading formats.

1. Identify the affected requirement and implementation files; consult docs/ASSUMPTIONS.md and docs/HUMAN_CHECKLIST.md where relevant.
2. Make a targeted change, preserving the configuration and component responsibilities described in the architecture reference. Document package additions and decisions not specified by IU as required by preamble/AGENTS.md.
3. Use the [academic-formatting skill](../academic-formatting/SKILL.md) for formatting behavior and the [academic-citations skill](../academic-citations/SKILL.md) for citation/bibliography behavior. Do not activate these for unrelated changes.
4. Use [latex-validation](../latex-validation/SKILL.md) for applicable builds, tests and checks; inspect the output before claiming compliance. Preserve expected test results and update requirement/actual documentation when behavior changes.

For test-only or configuration changes, select the relevant verification based on affected behavior in addition to any mandatory checks; do not claim a test has passed without running it.
