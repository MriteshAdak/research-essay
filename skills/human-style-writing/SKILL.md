---
name: human-style-writing
description: Enforce natural, human-style academic and technical prose by eliminating common LLM punctuation habits, banned vocabulary, and synthetic sentence templates. Use when drafting, revising, or auditing prose.
---

# Human-Style Writing Guidelines

Apply these rules whenever drafting, editing, or reviewing prose to prevent recognizable AI-generated writing patterns.

## Punctuation and Inline Formatting

- **Zero em-dashes:** Never use `---` or `—`. Use commas, parentheses, or separate sentences instead.
- **No mid-sentence dramatic colons:** Avoid colons used inside sentences for rhetorical emphasis.
- **No inline bolding in body paragraphs:** Keep body prose plain without bolded lead-ins or mid-sentence emphasis.

## Banned Vocabulary

Do not use any of the following words (or their inflections):

- `delve`, `landscape`, `paradigm`, `realm`, `tapestry`
- `foster`, `underscore`, `bolster`, `leverage`, `navigate`
- `pivotal`, `crucial`, `vital`, `paramount`, `cornerstone`
- `nuanced`, `multifaceted`, `holistic`, `seamless`, `robust`, `intricate`, `ever-evolving`

## Prohibited Sentence Templates

- **False-contrast framing:** Avoid constructions such as "not only X, but also Y", "not merely X; rather, Y", and "less about X and more about Y".
- **Trailing participial clauses:** Avoid appending present-participle commentary at the end of sentences (e.g., "..., ensuring...", "..., highlighting...", "..., underscoring...", "..., fostering...").
- **Forced triplets:** Avoid defaulting to three-item lists of adjectives or nouns for rhetorical rhythm.
- **Inflated significance wrap-ups:** Do not end sections or paragraphs with grand statements about broad importance; close cleanly on a concrete point.
- **Mechanical structural repetition:** Avoid mirrored paragraph templates, stock gap-closing phrases, consecutive `whereas`/`while` contrasts, and over-packed list sentences.

## Core Prose Mechanics

- Use concrete technical subjects and plain active verbs.
- Use exact terminology from the underlying sources rather than generic synonyms.
- Vary sentence length and clause structure naturally across paragraphs.
- Write argument-driven prose rather than sequential source summaries.

## Pre-Output Check

Before finalizing text, scan for and remove:
1. Any `---` or `—` character.
2. Any word from the banned vocabulary list.
3. Any false-contrast frame, trailing participial clause, forced triplet, or inflated closing sentence.
4. Any mid-sentence dramatic colon or inline bolding inside body paragraphs.
