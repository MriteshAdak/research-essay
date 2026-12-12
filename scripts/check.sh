#!/usr/bin/env bash
set -u

FOUND=0

print_matches() {
    local label="$1"
    shift
    if [ "$#" -eq 0 ]; then
        return
    fi
    local matches
    matches=$(grep -nE "$label" "$@" 2>/dev/null || true)
    if [ -n "$matches" ]; then
        printf "%s\n" "$matches"
        FOUND=1
    fi
}

# (a) Unresolved markers in essay .tex files (excluding tests/).
TEX_FILES=()
for f in main.tex config.tex preamble/*.tex frontmatter/*.tex chapters/*.tex backmatter/*.tex; do
    if [ -f "$f" ]; then
        TEX_FILES+=("$f")
    fi
done

if [ "${#TEX_FILES[@]}" -gt 0 ]; then
    print_matches 'LOCATOR-MISSING|PDF-PAGE-|\[Placeholder' "${TEX_FILES[@]}"
fi

# (b) Undefined citation and reference warnings in main build .log and .blg.
LOG_FILES=()
for f in build/*.log; do
    if [ -f "$f" ]; then
        LOG_FILES+=("$f")
    fi
done

BLG_FILES=()
for f in build/*.blg; do
    if [ -f "$f" ]; then
        BLG_FILES+=("$f")
    fi
done

if [ "${#LOG_FILES[@]}" -gt 0 ]; then
    print_matches 'LaTeX Warning: Citation .* undefined|LaTeX Warning: Reference .* undefined|LaTeX Warning: There were undefined references|Package biblatex Warning: The following entry could not be found' "${LOG_FILES[@]}"
fi

if [ "${#BLG_FILES[@]}" -gt 0 ]; then
    print_matches "WARN - I didn't find a database entry for|ERROR -" "${BLG_FILES[@]}"
fi

# (c) Missing hyphenation pattern warnings across main and test logs.
ALL_LOGS=()
for f in build/*.log build/test/*.log; do
    if [ -f "$f" ]; then
        ALL_LOGS+=("$f")
    fi
done

if [ "${#ALL_LOGS[@]}" -gt 0 ]; then
    print_matches 'No hyphenation patterns' "${ALL_LOGS[@]}"
fi

if [ "$FOUND" -ne 0 ]; then
    exit 1
fi

printf "All checks passed with no issues found.\n"
exit 0
