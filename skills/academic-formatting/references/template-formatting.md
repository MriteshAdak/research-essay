## Citation Typography

### Presentation Requirements

- Render parenthetical in-text citations in italics.
- Render citation text one font-size step smaller than
  the surrounding body text, using `\small` for citations
  in normal-sized body text.
- For narrative citations, retain the author name in the
  surrounding prose's normal typography and apply the
  citation typography to the parenthetical year and locators.
- Apply these conventions consistently to single-source,
  multiple-source, and secondary citations.
- Preserve all required citation punctuation, author names,
  publication years, and locators.
- Do not apply these typography rules to bibliography
  entries or figure and table source lines.

### Implementation Requirements

- Implement citation typography centrally through the
  LaTeX citation configuration in `preamble/bibliography.tex`.
- Do not manually wrap individual citation commands in
  font-size or emphasis commands within chapter files.
- Restrict citation styling to its intended scope so that
  surrounding prose retains its original typography.
- Preserve biblatex-apa citation behavior and IU-specific
  citation semantics.

### Academic Compliance

Citation typography is a project-specific presentation
preference, not an established APA 7 or IU requirement.

Before implementation:

- Check `docs/REQUIREMENTS.md` for conflicts.
- Record the presentation decision in `docs/ASSUMPTIONS.md`.
- Report any potential conflict with IU requirements.

### Verification

Inspect the rendered PDF to verify:

- Correct italicization.
- Correct relative font size.
- Consistency across citation types.
- Preservation of citation punctuation.
- No unintended styling of surrounding prose.
- No unintended changes to bibliography entries.

Follow the LaTeX validation skill after implementation.