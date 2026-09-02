# Terminal review record

Date: 2026-09-02 KST.
Target: Combinatorica.
Canonical source: `main.tex` with `sharp_four.tex`.

## Current submission facts

- Title: **Near-Balanced Permutations at Every Size**.
- Final PDF: 26 US-letter pages, 11-point text, one-inch margins.
- Submission source ZIP contains exactly `main.tex`, `sharp_four.tex`, and
  `SOURCE_README.txt` and compiles independently.
- The validation source ZIP uses only the Python standard library; a fresh
  extraction runs 27 tests successfully.
- Checksums for the writing release, validation release, and frozen archive
  verify.

## Mathematical re-review

The repaired manuscript received the following independent read-only findings.

- **Proof-repair audit: PASS (confidence 0.90).**  Lemma 4.2 now gives the exact
  ordered-tuple decompositions, enumerates every bad collision type, proves the
  centered mass inequality, and retains the correct `2^k/k!` factor.
  Proposition 8.2 now sums all admissible colours before applying core
  uniformity; its partial-composition formula, one- and two-indicator density
  replacements, and error orders were checked line by line.
- **Full mathematical regression: no substantive blocker (confidence
  0.88--0.95 across the top-level and specialist checks).**  The main theorem,
  exact profiles, defect-two formula, aspect results, mechanical-selector
  limit, dimension search, and odd completion survived symbolic and finite
  checks.  One technical reviewer used the label **Accept** rather than Strong
  Accept because that assignment intentionally excluded novelty and editorial
  scoring; it identified no mathematical repair.
- **BLL correction audit: PASS.**  The final Springer article, DOI
  `10.1007/s00493-024-00127-x`, uses the same signed rotated-grid construction,
  size parameter, and centered discrepancy statistic.  Direct enumeration and
  the manuscript's exact table support `5/36 m^6 + O(m^4)` and disprove the
  printed `2/9 m^6 + O(m^5)` coefficient for this construction.  The manuscript
  now calls this an explicit correction and distinguishes the `m`- and
  `N=2m^2`-normalizations algebraically.
- **Integrated generalist/novelty review: Strong Accept (confidence about
  0.80).**  It found no P0/P1 correctness issue and no directly competing
  all-size log-free construction.
- **Editorial and visual review: Strong Accept (confidence 0.91).**  The revised
  title, primary/secondary contribution hierarchy, construction schematic,
  collision example, and streamlined scope language resolved the prior
  accessibility objections.  Full-page rendering found no clipping,
  overlap, malformed float, or page-limit issue.

## Artifact issue found and repaired

The first artifact pass correctly withheld approval for three release-hygiene
problems: a host-local author-metadata path, host-local temporary paths in the
packaged validation script, and stale `25 pages` / `25 tests` statements in this
record.  They were repaired as follows.

- The release document no longer exposes a local filesystem path.
- Build and package scripts derive a unique temporary directory from
  `SSAL12_TMP_ROOT`, `TMPDIR`, or `$HOME/tmp/tasks`; no host-absolute path is
  embedded in either release.
- This record now reports 26 pages and 27 tests.
- The previously untracked consolidation is recorded in version control rather
  than depending on the working tree.

The finite tests support, but do not replace, the manuscript proofs.  In
particular, the partial-row test checks the exact composition identity for a
nontrivial incomplete row, while the asymptotic density replacement is proved
in the manuscript by Abel summation and bounded prefix discrepancy.

## Remaining external gate

The package is technically ready.  Author identities, affiliations,
corresponding-author designation, manuscript ownership, and approval of the
explicit correction to the published BLL coefficient remain human author
responsibilities before external submission; see
`AUTHOR_CONFIRMATION_REQUIRED.md`.
