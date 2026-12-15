#!/usr/bin/env bash
set -euo pipefail

PROMPTS_DIR="${1:-./prompts}"
MODEL="gemini-4-hydrogen"
EFFORT="xhigh"
LOG_DIR="${2:-./agy-runs}"

if [[ ! -d "$PROMPTS_DIR" ]]; then
  echo "Error: prompts directory not found: $PROMPTS_DIR" >&2
  exit 1
fi

mkdir -p "$LOG_DIR"

shopt -s nullglob
files=("$PROMPTS_DIR"/*)

if [[ ${#files[@]} -eq 0 ]]; then
  echo "No files found in $PROMPTS_DIR" >&2
  exit 1
fi

for file in "${files[@]}"; do
  [[ -f "$file" ]] || continue

  base_name="$(basename "$file")"
  log_file="$LOG_DIR/${base_name}.log"
  prompt_text="$(<"$file")"

  echo "=== Running fresh agy session for: $file ==="
  agy \
    --model "$MODEL" \
    --effort "$EFFORT" \
    -p "$prompt_text" \
    > "$log_file" 2>&1
  echo "Saved output to: $log_file"
done