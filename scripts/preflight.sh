#!/usr/bin/env bash
set -u

FAIL_COUNT=0

pass() {
    printf "PASS: %s\n" "$1"
}

fail() {
    printf "FAIL: %s\n" "$1"
    FAIL_COUNT=$((FAIL_COUNT + 1))
}

warn() {
    printf "WARN: %s\n" "$1"
}

check_cmd() {
    local cmd="$1"
    local args="${2:---version}"
    if command -v "$cmd" >/dev/null 2>&1; then
        local out
        if out=$("$cmd" "$args" 2>&1 | head -n 1); then
            pass "$cmd ($out)"
        else
            pass "$cmd (available at $(command -v "$cmd"))"
        fi
    else
        fail "$cmd not found in PATH"
    fi
}

check_cmd "xelatex" "--version"
check_cmd "biber" "--version"

if command -v fc-list >/dev/null 2>&1; then
    ARIAL_MATCHES=$(fc-list | grep -i arial || true)
    if [ -n "$ARIAL_MATCHES" ]; then
        FIRST_ARIAL=$(printf "%s\n" "$ARIAL_MATCHES" | head -n 1)
        pass "Arial font found via fc-list ($FIRST_ARIAL)"
    else
        fail "No Arial font found via fc-list | grep -i arial"
    fi
else
    fail "fc-list not found in PATH"
fi

PACKAGES=(
    fontspec.sty
    babel.sty
    american.ldf
    geometry.sty
    setspace.sty
    titlesec.sty
    csquotes.sty
    caption.sty
    graphicx.sty
    biblatex.sty
    apa.cbx
    apa.bbx
)

if command -v kpsewhich >/dev/null 2>&1; then
    for pkg in "${PACKAGES[@]}"; do
        if PATH_FOUND=$(kpsewhich "$pkg" 2>/dev/null) && [ -n "$PATH_FOUND" ]; then
            pass "kpsewhich $pkg ($PATH_FOUND)"
        else
            fail "kpsewhich $pkg not found"
        fi
    done
else
    fail "kpsewhich not found in PATH"
fi

WARN_CMDS=(pdfinfo pdffonts pdftotext pdftoppm)
for cmd in "${WARN_CMDS[@]}"; do
    if command -v "$cmd" >/dev/null 2>&1; then
        pass "$cmd ($(command -v "$cmd"))"
    else
        warn "$cmd not found in PATH (optional verification tool)"
    fi
done

if [ "$FAIL_COUNT" -gt 0 ]; then
    printf "\nPreflight finished with %d failure(s).\n" "$FAIL_COUNT"
    exit 1
fi

printf "\nPreflight passed.\n"
exit 0
