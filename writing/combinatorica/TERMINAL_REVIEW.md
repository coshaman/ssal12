# Terminal review record

Date: 2026-09-02 KST.
Target: Combinatorica.
Canonical source: `main.tex` with `sharp_four.tex`.

## Current submission facts

- Title: **Near-Balanced Permutations at Every Size**.
- Final PDF: 30 US-letter pages, 11-point text, one-inch margins.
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
- This record now reports 29 pages and 27 tests.
- The previously untracked consolidation is recorded in version control rather
  than depending on the working tree.

The finite tests support, but do not replace, the manuscript proofs.  In
particular, the partial-row test checks the exact composition identity for a
nontrivial incomplete row, while the asymptotic density replacement is proved
in the manuscript by two explicit Abel-summation steps and bounded prefix
discrepancy.  The separate coefficient audit compares complete direct
enumeration with the exact square-profile formula through grid side seven.

## Final manuscript-only acceptance hardening

A fresh referee-style read found one true expositional error and several
compressed proof transitions.  The active 29-page source now:

- gives the exact cardinality
  `2^k r (k-1)! binom(a,k-1) binom(b-1,k-1)` of the clean partial-row
  class and distinguishes its possible `Theta_k(E^(k-1/2))` size from its
  `O_k(E^(k-1))` centred profile;
- separates repeated labelled points, repeated cells, and one-axis
  collisions, and treats the repeated-cell mixed defect-two case before the
  independent forced-colour argument;
- displays the complete `A_m` interval ledger and the endpoint behavior under
  the appended block;
- makes boundary-leading colour aggregation explicit, retaining the full
  admissible-colour sum before invoking uniformity;
- replaces the odd inserted-point heuristic by the exact complete-core count
  `2^3 binom(a,3) binom(ell,t-1) binom(b-ell,4-t) + O(b^5)` and states the
  finite-pattern uniformity needed to pass the maximum through the limit; and
- supplies direct composition ledgers and a local-statistic audit for the two
  extremal four-patterns before converting the BLL coefficient from grid side
  to permutation size;
- maps every one of the 24 four-patterns into the eight aspect classes used in
  the extremal comparison; and
- places a complete four-row degree-and-centering audit at the start of the
  boundary-leading reduction, explicitly separating clean, defect-one, and
  lower-order composition strata.

The rebuilt article remains within the 30-page venue limit.  All 27 tests, the
formula-free BLL audit, fresh source-archive compilation, release checksums, and
visual inspection of the modified pages pass.

## Final closure review

A final paper-only Combinatorica closure review returned
`strong_accept/no_revision`.  It confirmed that Remark 7.5 now identifies the
common construction and statistic, performs both grid-side and permutation-size
normalizations, states that the correction changes the displayed constant but
not the `O(N^3)` order, and supplies finite cross-checks.  It also confirmed that
the complete 24-pattern aspect table is present and that the 29-page manuscript
satisfies the official 30-page limit.  No mandatory revision remained.

## Additional paper-only auditability hardening

A later hostile read did not produce a counterexample but identified two places
where a referee still had to reconstruct a short bijection.  The active source
now removes that burden.  Lemma 4.2 enumerates the four colour pairs on an
$x$-edge, proves the two-to-one realization count for either resolution, invokes
the symmetric $y$-edge statement, and explains explicitly why the matching and
repeated-cell hypotheses make all edge constraints independent.  It further
separates one fixed joint resolution from the full colour set: each resolution
has $2^{k-m}$ realizing words, the $2^m$ resolution classes partition all $2^k$
words, and multiplication of its jitter probability $2^{-m}$ by the
normalization $2^k$ gives the same mass.  In Proposition 8.2, the
defect-one density-replaced term is now factored as a scalar
$\gamma_{\alpha,\beta}$ times a complete-row profile
$U_{\alpha,\beta}(\tau)$; Lemma 4.1 makes the latter independent of $\tau$, so
its centred contribution vanishes transparently.  The article remains 29 pages,
and clean and fresh-archive builds retain embedded fonts, US-letter format, and
no unresolved references, duplicate labels, or overfull boxes.  A hostile
closure reread of the corrected normalization returned
`strong_accept/no_revision`, explicitly confirming that the $2^m$ classes
partition all $2^k$ words and that no multiplicity or normalization ambiguity
remains.

## Post-closure literature auditability

A skeptical delta referee asked that the previous all-size benchmark expose all
quantifiers, normalizations, and implicit-constant dependencies rather than
leaving them inside the cited proofs.  The introduction now states Cooper's
uniform comparison for every $k$, $N$, and $\pi\in\mathfrak S_N$, defines the
unnormalized interval discrepancy $D(\pi)$, fixes
$\alpha=(\sqrt5-1)/2$, defines the all-size S\'os family by ranking fractional
parts, and writes the resulting constant dependence as $O_{k,\alpha}$.

A fresh isolated zero-tolerance review of that final text returned
`strong_accept/no_revision` with confidence `0.93` and no mandatory findings.
It specifically confirmed the discrepancy normalization, quantifier and
constant uniformity, tie-free S\'os definition, and the logical use of Cooper's
cited results.  The final page-2 layout remains clean and the article remains
29 pages.

A delayed wording review then asked that the comparison distinguish an explicit
family from an explicit constant and avoid suggesting that Cooper's logarithm
is intrinsic.  The final primary-contribution paragraph now states the exact
domain $N\ge k\ge4$, repeats the finite-size inequality for $(\Pi_N)$, scopes
both asymptotics to fixed $k$ and fixed $\alpha$, and says only that the new
family improves Cooper's corresponding upper bound by a logarithmic factor.
A fresh zero-tolerance review of this final wording returned
`strong_accept/no_revision` with confidence `0.96` and no mandatory findings.

## 2026-09-03 terminal re-review after final refinements

The terminal editorial audit first identified two local notation defects: the
symbol `alpha` had been reused both for the Sós parameter and the optimal
four-point aspect, and the `A_m` inverse-position ledger used an undeclared
`rho`.  The paper now writes the optimal aspect as
`kappa=3-sqrt(5)`, writes `A_m^(-1)` directly throughout that ledger, and
calls `6,12,...,6(m-1)` its peak positions rather than its “values.”
Fresh build and visual inspection confirmed these repairs; at that stage the
article remained 29 pages.

A fresh isolated Combinatorica editorial/auditability referee then returned
`strong_accept/no_revision` with confidence `0.95`, no major findings, and no
minor findings.  It expressly confirmed the title and abstract, claim
hierarchy, notation, source/PDF synchronization, finite ledgers, Section 8
architecture, bibliography, declarations, typography, and compliance with the
30-page limit.

A qualitatively distinct hostile mathematical delta referee then returned
`strong_accept/no_revision` with confidence `0.98`, again with no major or
minor findings.  It verified the uniform relative density consequence, the
even/odd cancellation in the fixed-pattern coefficient corollary, and the
semantic correctness of the
`kappa` and `A_m^(-1)` notation repairs.  No manuscript revision remains.

## Delayed-expansion closure

A delayed pre-revision technical audit exposed one further quantitative
consequence latent in the exact finite coefficient.  Corollary 6.2 now gives
the uniform prefactor
`14/3+O(1/k+k^2/N)` for `k->infinity` and `k=o(N^(1/2))`; the paper also
makes the standardization example, unpaired color-zero keys, nonintegral
ordinate, and full 24-pattern coverage explicit.

A fresh hostile technical referee returned `strong_accept/no_revision` with
confidence `0.97`, no major findings, and no minor findings.  It rederived the
even/odd transfer, aspect expansion, exact `14/3` coefficient, and binomial
normalization.  A separate severe Combinatorica editorial referee returned
`strong_accept/no_revision` with confidence `0.98`, again with no major or
minor findings.  It confirmed that the result earns its page cost, that the
new auditability sentences are useful rather than clutter, and that the
synchronized 30-page artifact remains publication-ready.

A final delayed minor finding concerned the word “values” in the inverse-peak
sentence.  After replacing it by “peak positions,” a fresh hostile delta
referee returned `strong_accept/no_revision` with confidence `0.99`, no major
findings, and no minor findings.  It checked the inverse ledger, the $m=2$
edge case, and the deductions $X=2$ and $Y=m-1$ directly in the rebuilt PDF.

## Remaining external gate

All author-side facts needed in the manuscript are now confirmed: the displayed
author block, current-manuscript approval, originality and non-simultaneous
submission, the BLL comparison, no funding, no acknowledgments, and no
financial or non-financial conflicts. The declarations are printed in the
manuscript and recorded in `AUTHOR_CONFIRMATION_REQUIRED.md`.

External submission was expressly **not authorized yet**. Do not upload, publish,
accept a license, or contact third parties until that authority is given.
