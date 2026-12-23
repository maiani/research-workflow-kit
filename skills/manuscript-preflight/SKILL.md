---
name: manuscript-preflight
description: Review and polish a scientific LaTeX manuscript, thesis, or supplement for journal or arXiv submission, or recheck findings after corrections.
---

# Manuscript Preflight

Follow the project's instructions and build documentation. In workflow projects,
use the pinned `.research-workflow/skills/manuscript-preflight/SKILL.md` and its
checker, with context and journal rules from the same snapshot's `conventions.md`.
Before version 4.0 the snapshot folder was `.workflow/`.

Report findings by default. Edit when requested or required by the task.
An editorial audit cannot establish scientific validity or guarantee acceptance.

## Scope

- Audit a typical article in full. When the user names particular concerns,
  audit only the matching checklist sections and say so.
- For a quick pass or a long manuscript (thesis, long review, main text plus
  supplement), run the checker plus abbreviation, symbol, cross-reference,
  citation, and submission-blocker checks. State which sections were deferred.
- For a follow-up, start from the previous report: recheck its findings and the
  material changed since, and widen the audit when the changes warrant it.

## Audit

1. Identify the main text, supplements, target venue, and intended submission
   contents. If the project has several papers, audit the requested one and
   check its citations of the others and the values and notation they share.
   Assess bundle hygiene against what will be submitted: private notes and
   response material may legitimately remain in a working checkout.

2. Build with the project's documented command when practical, otherwise
   `latexmk -pdf -interaction=nonstopmode -halt-on-error <main.tex>`. Inspect
   the PDF and the relevant `.log`, `.blg`, `.bbl`, and `.aux` output. If a
   build or visual check is unavailable, continue with source checks and report
   the limitation.

3. Run the standard-library checker from this skill's folder (resolve symlinks):

   ```sh
   python <skill-folder>/scripts/check_manuscript.py <manuscript-dir>
   ```

   Add `--json` for structured output. Verify the reported roots and skipped
   files, especially backups, latexdiffs, and response letters. Select a root
   with `--main path/to/file.tex`. Logs default to latexmk's `$aux_dir` or
   `$out_dir`, then beside the source. Use `--log-dir` relative to the working
   directory for other builds. Treat ERRORs as Must-fix candidates and verify
   WARN and INFO findings in context.

4. Apply the relevant sections of
   [the editorial checklist](references/checklist.md). Read the prose near each
   important symbol's first use. Verify current venue rules before reporting a
   submission requirement.

## Report

Give the entry points, scope, checks performed, and their limitations, then:

- **Must fix:** compile or submission blockers, undefined references or
  citations, an abbreviation not expanded at first use, an ambiguous symbol, or
  a clear typo.
- **Should fix:** style and consistency, weak cross-reference wording,
  unnecessary abbreviations, unused or deprecated packages, source-bundle
  hygiene, or avoidable LaTeX fragility.
- **Consider:** judgment calls, venue-style choices, and clarity suggestions.

Cite file and line, quote only enough to locate each issue, and give exact
replacements for local prose fixes. Separate confirmed findings from heuristics.

In a research-workflow project, save the report as
`workspace/preflight/YYYY-MM-DD.md`, since it may quote private notes, or as
`workspace/preflight/<manuscript-folder>/YYYY-MM-DD.md` with several papers,
and record its path and the blocking findings in the journal; a follow-up
starts from it. Otherwise return the report in the conversation and save it
only where the user asks, outside the submission sources.

## Corrections

- Make minimal, local, source-preserving edits. Preserve author voice, journal
  macros, and typography conventions; propose substantial rewrites separately.
- Do not silently change scientific claims, equations, definitions, notation,
  units, author names, affiliations, acknowledgments, funding text, or
  bibliography metadata.
- Report anonymization edits and missing required statements (author
  contributions, competing interests, funding) for the authors to decide; do not
  draft them.
- Rerun the affected checks, and rebuild and inspect the PDF after changes that
  affect rendered output.
