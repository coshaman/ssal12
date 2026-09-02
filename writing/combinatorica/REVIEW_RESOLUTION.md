# Resolution of manuscript-only referee issues

Date: 2026-09-02 KST.

This is a claim-level disposition record, not a substitute for the manuscript proofs or the validation report.

## Current scope

The active submission is a focused 26-page article. Its primary result is one explicit, pattern-length-independent permutation family attaining `O_k(N^(k-1))` profile discrepancy at every integer size. Exact complete-rectangle profiles, fixed-aspect optimization, and the exceptional four-pattern completion are structural consequences of the same signed-grid mechanism.

The superseded factorial, packet-transport, perturbation, square-obstruction, fixed-offset, and near-top programs remain outside the active paper. No abstract, theorem, conclusion, or availability statement depends on them.

## Resolved technical blockers

1. **Proposition 8.2 now preserves the required colour aggregation.** For every pair of coordinate-block compositions, equation `(8.4)` writes the entire partial-row contribution as
   `binom(a,p-1) w_tau(alpha,beta) S_Q(b,R)`. The selector condition depends only on the coordinate blocks, so the full admissible-colour sum remains intact. The one- and two-indicator density replacement is proved by Abel summation. Only after this replacement does the proof invoke Lemma 4.1, separately for the two single-collision composition types. The text expressly does not claim uniformity for a fixed sign word.

2. **Lemma 4.2 now states the exact normalization identity.** The proof defines the ordered-tuple vectors `A_z` and `B_z`, writes `k! P_F = sum_z A_z` and `J_F = sum_z B_z`, and proves `A_z=B_z` for every disjoint equality matching by counting colour resolutions. A coordinatewise nonnegative-mass inequality supplies the claimed `2^k` centered-norm bound for each bad tuple.

3. **The published square coefficient is reconciled as a correction, not a normalization difference.** The manuscript identifies Beniamini--Lavee--Linial's `P(epsilon) union P(-epsilon)` with the same finite permutation defined by the displayed key orders, uses the same size `N=2m^2` and centered profile statistic, and derives `5m^6/36+O(m^4)=5N^3/288+O(N^2)`. It contrasts this directly with the printed `2m^6/9+O(m^5)=N^3/36+O(N^(5/2))`. The exact `m=4` values `#_1234=1040` and `delta=1375/3` provide a finite check. Crossref and Springer Crossmark showed no posted correction to the predecessor as of this review.

4. **The primary-theorem hierarchy is explicit.** The title now uses “size” rather than the ambiguous “order.” The abstract and introduction label the all-size theorem as the primary contribution and the exact/aspect results as secondary structural consequences. Scope qualifications are consolidated rather than repeated defensively.

5. **The cancellation mechanism is visible before the dense proofs.** A native LaTeX schematic shows the two signed sheets, the partial row, and the hierarchy from collision-free configurations through isolated equality pairs to interacting wedges. A nearby worked explanation gives the `2^k`, `2^(k-1)`, and interacting-collision cases. The figure has source-level alt text and no external-file dependency.

6. **Compressed finite arguments were made auditable.** The six strings defining `A_m` are shown to partition `[6m-1]`, and the peak sets of `A_m` and its inverse are justified from block monotonicity and junction inequalities. The manuscript already contains the complete defect-two orientation table, the six square profile classes, the eight four-pattern limiting values, and the deterministic irrational-aspect search; these were retained rather than replaced by computational assertions.

## Verification boundary

The manuscript proofs are self-contained. The standard-library validation suite supplies regression evidence only. It now has 27 passing tests, including two checks targeted at the repaired Proposition 8.2 argument:

- uniformity of the distinguished largest-row defect-one subclasses; and
- exact equality between direct partial-row profiles and the complete composition/colour-word formula.

The submission source archive recompiles independently. The released PDF has 26 US-letter pages, 11-point source, one-inch margins, embedded fonts, no unresolved references or citations, no duplicate labels, and no overfull boxes. The source ZIP, validation ZIP, recorded results, and release checksums are regenerated from the current files.

## External gate

Author confirmation remains necessary for the explicit correction of the predecessor's printed coefficient and for authorship, affiliation, funding, conflict, and submission declarations. See `AUTHOR_CONFIRMATION_REQUIRED.md`. No upload or public release is authorized by this record.
