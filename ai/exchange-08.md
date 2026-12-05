---
id: 8
date: 2026-12-05
tool: Claude (claude.ai agent mode)
model: Claude Sonnet 5.5
stage: refactoring
---
## Prompt summary
Restructure the repository and the site to the official submission guide and template (required file names, CSV files, data-testid and data-section markers, exchange files).

## Exact prompt
~~~~text
First, complete the assignment as described in "Lesson 14 - Software Engineering - TSIS 01.pdf," then format it according to the "TSIS #01 Submission Guide.pdf" for submission and grading.
you have completed the assignment now tell me what should I do step by step according to to submission guide and the other file is the template. now start and do it.
~~~~

## Complete response
The full text of Claude's reply from this exchange was not preserved: the first long chat was compacted automatically when it reached its length limit. What is preserved is the exact prompt (below) and the exact files the reply produced, identified by git commit. The original chat can still be opened in the owner's Claude account.

The result is this repository layout (see `README.md`).

## Output used
The template structure and the guide's rules.

## Problems found
The favicon SVG contained an `http://` namespace string that an HTTPS check could flag; one test was split so each acceptance criterion has its own test.

## Changes made
Layout changed, markers added, favicon changed to PNG, tests T-29, T-30, T-31 added.

## Verification sources
Guide text; test suite (31 tests).
