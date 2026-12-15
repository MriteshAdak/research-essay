# Project instructions

## Project and research scope
LaTeX Master's research essay at IU International University of Applied Sciences (XeLaTeX / TeX Live 2025/dev, biber 2.20, Arial). Follow IU's General Citation Guidelines (APA 7 with IU-specific rules).

**Research question:** Which methods can organizations use to securely manage external identities throughout their lifecycle in corporate IT systems?

**Objective:** Investigate and critically evaluate methods for securely managing external human and external machine identities throughout their lifecycles in corporate IT environments, assessing security contributions, applicability, limitations, and integration into a coherent lifecycle-management approach.

Focus exclusively on external human and external machine identities in third-party relationships and their access to corporate IT systems. Do not make internal identities a separate topic or parallel comparison; mention them only to explain an interaction, dependency, or distinction. Cover methods, technologies, standards, and governance across onboarding/provisioning, monitoring, lifecycle changes, and termination, comparing shared principles and differences between external human and machine identities.

Target 5,000–6,000 words (~20% introduction, ~70% main body, ~10% conclusion). Follow the active six-chapter outline.

## Workspace and global safeguards
- Run commands from the project root. Prose: `chapters/01-introduction.tex` through `06-conclusion.tex`.
- Literature: `sources/text/<bibkey>.txt`, indexed in `sources/MANIFEST.md`; subsection evidence: `notes/`. Do not read or expect PDFs inside `chapters/`.
- Never invent or estimate a locator, bibliography entry, or source claim.
- Do not edit `references.bib` or `preamble/` unless explicitly asked. Before modifying the template, `preamble/`, `config.tex`, `frontmatter/`, `backmatter/`, `tests/`, or curating `references.bib`, read `preamble/AGENTS.md` explicitly, even outside that directory.

## Mandatory skill routing
Before acting, identify all applicable skills and read and follow their SKILL.md files. Paths are relative to the project root. Use native skill discovery if configured; otherwise read these paths directly. Do not load unrelated skills. Reassess when the task changes and follow conditional dependencies.

- [Academic writing](skills/academic-writing/SKILL.md): drafting, revising or evaluating academic prose.
- [Human-style writing](skills/human-style-writing/SKILL.md): required alongside academic writing for every drafting, revising or reviewing task that creates or changes essay prose.
- [Academic citations](skills/academic-citations/SKILL.md): source-based claims, literature evidence, citations, locators or quotations.
- [Academic formatting](skills/academic-formatting/SKILL.md): headings, emphasis, footnotes, appendices, figures or tables.
- [LaTeX validation](skills/latex-validation/SKILL.md): compilation, troubleshooting, chapter additions or renames, and mandatory checks after editing `chapters/`, `frontmatter/`, `backmatter/`, `config.tex`, or `references.bib`.

- [LaTeX template maintenance](skills/latex-template-maintenance/SKILL.md): changes to template implementation, configuration, frontmatter, backmatter or template tests; not ordinary prose or citation edits.

Read each applicable skill once per task; follow conditional links only when their triggers apply. Do not recursively reload skills already read.

Global safeguards and applicable directory instructions remain binding when using any skill.
