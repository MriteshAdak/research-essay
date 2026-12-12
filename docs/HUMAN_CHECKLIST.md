# Human Verification Checklist

Items marked `NOT VERIFIED` that require human inspection or comparison against MS Word / IU templates:

- **1.5 line spacing equivalence to MS Word:** Check body text on Arabic pages 1–2 of `build/test/citation-test.pdf` (logged `\baselineskip` is `16.49677pt` for `10.95pt` LaTeX 11 pt base) and Bibliography on Arabic page 3 against IU's MS Word 1.5-line-spacing expectation.
- **Visual 6 pt paragraph spacing equivalence:** Check vertical gap between consecutive paragraphs in `build/test/citation-test.pdf` (Arabic page 1) and `build/main.pdf` (Arabic page 1) against MS Word's "6 pt after" paragraph spacing.
- **Full essay build with populated citations (`references.bib`):** After replacing `[Placeholder]` / `[Placeholder: ...]` text and adding citations from `references.bib`, inspect `build/main.pdf` to verify the Bibliography renders properly and `make check` exits 0.

## Required Pre-Submission Checks

- **Bibliography data (`references.bib`):** Verify each entry follows IU's DOI/URL rule (DOI if one exists; URL only for publicly accessible sources with no DOI; omit URL and cite as print if gated with no DOI) and year-of-publication rule (books, edited-book chapters, journal articles), and confirm personal communication (interviews, conversation notes, letters, emails, non-public internal documents) has no `.bib` entry.
- **Submission format (myCampus / Turnitin):** IU's guidelines refer to the myCampus Turnitin guidelines for submission, which were not available when the template brief was written; check myCampus before submitting to confirm whether a LaTeX-generated PDF is accepted.
- **Anti-plagiarism pledge and affidavit:** Submit the anti-plagiarism pledge and affidavit electronically via myCampus before submitting the essay.
