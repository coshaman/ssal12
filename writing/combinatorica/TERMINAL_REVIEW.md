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
  extraction runs 27 tests successfully. Its dedicated BLL audit uses a
  formula-free geometric enumerator for grid sides two through seven and
  matches the exact profile formula in every case. A relocated run under a
  different `HOME` also repackages the suite and audit successfully.
- Checksums for the writing release, validation release, and frozen archive
  verify. Repeating each package command from unchanged source produces
  byte-identical PDFs, ZIP archives, and text reports.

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
  now presents this as a direct construction-and-normalization comparison,
  distinguishes the `m`- and `N=2m^2`-normalizations algebraically, and records
  finite exact values at `m=2,3,4`.
- **Integrated generalist/novelty review: Strong Accept (confidence about
  0.80).**  It found no P0/P1 correctness issue and no directly competing
  all-size log-free construction.
- **Editorial and visual review: Strong Accept (confidence 0.91).**  The revised
  title, primary/secondary contribution hierarchy, construction schematic,
  collision example, and streamlined scope language resolved the prior
  accessibility objections.  Full-page rendering found no clipping,
  overlap, malformed float, or page-limit issue.

## Final risk-hardening re-review

- A fresh hostile mathematical audit gave **Accept** (confidence `0.88`) with
  no blocker or required edit. It identified only two places where another
  line could help a cautious reader: the endpoint term in the two-indicator
  Abel step and the constant in the continued-fraction rotation-gap estimate.
  The final source now states the support interval, retained endpoint bound,
  total-variation bound, recurrence
  `q_(n+1) <= (A+1)q_n`, and resulting `2(A+1)/L` gap explicitly.
- A qualitatively separate journal/editorial audit judged the manuscript
  itself **Strong Accept**. It temporarily scored the frozen artifact Accept
  because it caught an older validation ZIP whose audit still said `not run`
  for `m=5,6,7`. That was a concrete release-synchronization finding, not a
  paper defect. The release was regenerated; ZIP/live-source equality,
  checksums, and formula-free direct profile matches for every `2 <= m <= 7`
  now pass.
- A bounded post-fix worker completed those mechanical checks but was
  interrupted before returning a final score, so it is not counted as a vote.
  The same checks were rerun directly against the final release, including
  Ghostscript PDF rendering and repeated byte-identical package builds.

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
in the manuscript by two explicit Abel-summation steps and bounded prefix
discrepancy.  The separate coefficient audit compares complete direct
enumeration with the exact square-profile formula through grid side seven.

## Remaining external gate

All author-side facts needed in the manuscript are now confirmed: the displayed
author block, current-manuscript approval, originality and non-simultaneous
submission, the BLL comparison, no funding, no acknowledgments, and no
financial or non-financial conflicts. The declarations are printed in the
manuscript and recorded in `AUTHOR_CONFIRMATION_REQUIRED.md`.

External submission was expressly **not authorized yet**. Do not upload, publish,
accept a license, or contact third parties until that authority is given.
