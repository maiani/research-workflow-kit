---
name: research-literature
description: Find and compare scholarly sources, assess novelty, check what a citation supports, and maintain a research bibliography with Pynakes or BibTeX.
---

# Research Literature

Rules here are defaults; the project's AGENTS.md and the author's
instructions override them.

## Set the scope

For a citation check, identify the exact claim and inspect the cited work.
For a reference import, verify the record and update the bibliography.
Reserve a broader search for reviews, novelty questions or missing evidence.

For a review, define the question, comparison criteria and relevant limits
on dates, languages, methods or populations. Reuse earlier searches and
the project's bibliography. Record the search date, sources searched,
useful queries and material exclusions so the search can be continued.

## Find the closest evidence

- Search alternative terminology and competing explanations. Follow key
  references backward and later citations forward. Use reviews to map the
  field and primary sources to check the underlying results.
- Seek counterexamples and the closest earlier treatment of the same claim.
  For a focused review, stop when the requested comparison is supported or
  the agreed scope is exhausted. State gaps and access limits.
- Match preprints, published versions and corrections by identifier, title
  and authors. Cite the version actually checked. Preserve relevant changes
  and dates for priority questions. Count versions of one study only once.

## Assess the claim

Locate the passage, figure, table, equation or dataset that supports each
important claim. Record a precise locator and citation key or stable link.
Flag abstract-only evidence. A search snippet or verified identifier alone
cannot establish a paper's result.

Compare definitions, assumptions, methods, units, uncertainty and applicable
regimes before comparing numbers. Prefer original data. Identify estimates
read from a plot and any conversions. Separate what the authors report from
your inference or independent reproduction.

For several sources, use a compact comparison table when useful. Explain
which findings agree, where conditions differ and which disagreements remain.
For novelty, name the closest precedent, what it already establishes and
the precise difference. Bound any negative finding by the search performed.

## Maintain the bibliography

Use the existing bibliography and preserve citation keys, local annotations
and unrelated entries. In a kit project, add useful sources consulted to
`bibliography/<slug>.bib` even if the manuscript does not cite them. Keep
the manuscript's cited subset under its own revision process.

When Pynakes is available, check `pynakes capabilities` and the installed
command help. Set `bib` to the bibliography path and `query` to a search term.
Search first and reuse the key if the work already exists.

```sh
pynakes search "$bib" "$query"
```

For a missing source, set `identifier` to a DOI, arXiv identifier or supported
URL. Preview the import and check the proposed authors, title and version.

```sh
pynakes ref import "$bib" "$identifier" --dry-run
```

Once verified, import the record and lint the file.

```sh
pynakes ref import "$bib" "$identifier"
pynakes lint "$bib"
```

If Pynakes is unavailable, use verified BibTeX metadata and
check for duplicate keys and identifiers manually. Inspect the final diff
for unintended changes. Report unresolved records instead of guessing fields.

Keep local source copies in the project's private material store
(`bibliography/<slug>.files/` in kit projects). Link to the record from
any durable review. Keep search details in that review.
