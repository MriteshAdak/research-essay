SHELL := /usr/bin/env bash
XELATEX := xelatex -interaction=nonstopmode -halt-on-error
BIBER := biber
BUILD_DIR := build
TEST_BUILD_DIR := build/test

.PHONY: all pdf test check preflight clean

all: pdf

pdf:
	@if [ ! -f references.bib ]; then \
		echo "Error: references.bib not found in the project root."; \
		echo "Place your BibTeX/BibLaTeX file at ./references.bib before running 'make' or 'make pdf'."; \
		exit 1; \
	fi
	@mkdir -p $(BUILD_DIR)
	$(XELATEX) -output-directory=$(BUILD_DIR) main.tex
	$(BIBER) --output-directory=$(BUILD_DIR) main
	$(XELATEX) -output-directory=$(BUILD_DIR) main.tex
	$(XELATEX) -output-directory=$(BUILD_DIR) main.tex
	@if grep -n "No hyphenation patterns" $(BUILD_DIR)/main.log; then \
		echo "Warning: missing hyphenation patterns detected in $(BUILD_DIR)/main.log"; \
	fi

test:
	@mkdir -p $(TEST_BUILD_DIR)
	$(XELATEX) -output-directory=$(TEST_BUILD_DIR) tests/citation-test.tex
	$(BIBER) --output-directory=$(TEST_BUILD_DIR) citation-test
	$(XELATEX) -output-directory=$(TEST_BUILD_DIR) tests/citation-test.tex
	$(XELATEX) -output-directory=$(TEST_BUILD_DIR) tests/citation-test.tex
	@if grep -n "No hyphenation patterns" $(TEST_BUILD_DIR)/citation-test.log; then \
		echo "Warning: missing hyphenation patterns detected in $(TEST_BUILD_DIR)/citation-test.log"; \
	fi

check:
	@bash scripts/check.sh

preflight:
	@bash scripts/preflight.sh

clean:
	rm -rf $(BUILD_DIR)
