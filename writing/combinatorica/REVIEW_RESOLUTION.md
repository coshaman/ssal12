# Resolution of manuscript-only referee issues

Date: 2026-09-03 KST.

This is a claim-level disposition record, not a substitute for the manuscript proofs or the validation report.

## Current scope

The active submission is a focused 29-page article. Its primary result is one explicit, pattern-length-independent permutation family attaining `O_k(N^(k-1))` profile discrepancy at every integer size. The final statement also records the explicit fixed-pattern limsup coefficient `C_1(k)`, the quantitative growing-pattern prefactor `14/3+O(1/k+k^2/N)` for `k=o(N^(1/2))`, absolute density balance for `k=o(N^(1/3))`, and relative density balance for `k! k^3=o(N)`. Exact complete-rectangle profiles, fixed-aspect optimization, and the exceptional four-pattern completion are structural consequences of the same signed-grid mechanism.

The superseded factorial, packet-transport, perturbation, square-obstruction, fixed-offset, and near-top programs remain outside the active paper. No abstract, theorem, conclusion, or availability statement depends on them.

## 2026-09-03 complete-paper compression audit

A blind read of all 30 pages preceded consultation of this ledger.  It found no
demonstrated mathematical defect.  The supported edits merged repeated
literature and contribution summaries, removed two sentences that merely
restated displayed consequences, compressed the conclusion and declarations,
and deleted one illustrative three-row rational-approximant table whose text
explicitly said that it was not used in the proof.  No displayed theorem
formula, substantive theorem assertion, proof step, definition, exact extremal
table, finite BLL cross-check, or reference was removed.  The rebuilt paper is
29 pages, leaving one page of
revision slack.

Sections 7--8 still occupy roughly 17 pages because they carry the exact
composition formula, defect-two classification, all-pattern aspect
optimization, shifted-boundary asymptotics, deterministic dimension search,
and odd-order limit.  Removing either section, or compressing the composition,
Abel-summation, Diophantine, and 24-pattern ledgers further, would weaken the
stated structural theorems or their paper-only auditability.

## Resolved technical blockers

1. **Proposition 8.2 now preserves the required colour aggregation.** For every pair of coordinate-block compositions, equation `(8.4)` writes the entire partial-row contribution as
   `binom(a,p-1) w_tau(alpha,beta) S_Q(b,R)`. The selector condition depends only on the coordinate blocks, so the full admissible-colour sum remains intact. The one-indicator density replacement is proved by Abel summation. For two indicators the proof fixes the later selected ordinate, displays the exact completion weight, bounds every interval sum of the centred selector, and applies summation by parts a second time. Only after density replacement does the proof invoke Lemma 4.1, separately for the two single-collision composition types. The text expressly does not claim uniformity for a fixed sign word.

2. **Lemma 4.2 now states the exact normalization identity.** The proof defines the ordered-tuple vectors `A_z` and `B_z`, writes `k! P_F = sum_z A_z` and `J_F = sum_z B_z`, and proves `A_z=B_z` for every disjoint equality matching by counting colour resolutions. A coordinatewise nonnegative-mass inequality supplies the claimed `2^k` centered-norm bound for each bad tuple.

3. **The published square coefficient is reconciled by direct comparison, not attributed to a normalization difference.** The manuscript identifies Beniamini--Lavee--Linial's `P(epsilon) union P(-epsilon)` with the same finite permutation defined by the displayed key orders, uses the same size `N=2m^2` and centered profile statistic, and derives `5m^6/36+O(m^4)=5N^3/288+O(N^2)`. It contrasts this directly with the printed `2m^6/9+O(m^5)=N^3/36+O(N^(5/2))`. Exact discrepancies at `m=2,3,4` and `#_1234=1040` at `m=4` provide manuscript-level finite checks. A deterministic standard-library audit directly enumerates every complete profile for `2 <= m <= 7` and matches the exact formula throughout. Crossref and Springer Crossmark showed no posted correction to the predecessor as of this review.

4. **The primary-theorem hierarchy is explicit.** The title now uses “size” rather than the ambiguous “order.” The abstract and introduction label the all-size theorem as the primary contribution and the exact/aspect results as secondary structural consequences. Scope qualifications are consolidated rather than repeated defensively.

5. **The cancellation mechanism is visible before the dense proofs.** A native LaTeX schematic shows the two signed sheets, the partial row, and the hierarchy from collision-free configurations through isolated equality pairs to interacting wedges. A nearby worked explanation gives the `2^k`, `2^(k-1)`, and interacting-collision cases. The figure has source-level alt text and no external-file dependency.

6. **Compressed finite arguments were made auditable.** The six strings defining `A_m` are shown to partition `[6m-1]`; their monotonicity, joins, inverse peak positions, and complete four-interval `H_iV_i` ledger are displayed. The mixed defect-two argument now identifies the unique forced colour for each axis equality and gives the complete agree/conflict count, including the repeated-cell case. The manuscript contains six exact square-profile classes and all sixteen distinct odd four-pattern limiting values. The two-indicator Abel step names the exact support and bounds its endpoint and variation terms separately. The deterministic irrational-aspect search spells out `q_n >= L/(A+1)` and the resulting `2(A+1)/L` orbit-gap bound. None of these arguments is replaced by a computational assertion.

7. **The boundary cardinality and the coefficient normalization are explicit.** The manuscript no longer incorrectly describes the clean one-partial-point class as `O_k(E^(k-1))`; it records its possible `Theta_k(E^(k-1/2))` size and distinguishes that size from its `O_k(E^(k-1))` centred profile after mechanical-rank cancellation. Coordinate collisions, repeated cells with opposite colours, and forbidden repeated labelled points are separated. The bad-class and reserved-padding normalization is displayed as `(2J_k+3(k-1)+1)/k^2 = 2-3/k+2/k^2`. For the BLL comparison, direct composition ledgers for `1234` and `4213` and an independent local-statistic derivation expose the unscaled `m^6` coefficient before conversion to `N=2m^2`.

8. **The final referee audit is now visible at the exact points of use.** The four-point aspect calculation maps all 24 patterns into its eight Laurent classes rather than listing only the eight values. Proposition 8.2 now begins its asymptotic reduction with a four-row degree-and-centering table covering the clean, two defect-one, and lower-order composition strata. The accompanying warning states that the defect-one rows vanish only after density replacement and the full admissible-colour sum, not termwise.

9. **The previous all-size benchmark is now traceable at theorem level.** The
   introduction identifies Cooper's quantitative discrepancy-to-pattern step as
   Theorem 4.1 and the proof of Proposition 4.4, defines the exact interval
   discrepancy normalization, and states all quantifiers and the `k`-only
   dependence of the comparison constant. It fixes
   `alpha=(sqrt(5)-1)/2`, defines the associated all-size S\'os family by
   ranking fractional parts, and cites Theorem 3.24 of the arithmetic paper for
   `D(sigma_N)=O_alpha(log N)`. The resulting
   `O_(k,alpha)(N^(k-1) log N)` benchmark is therefore independently
   reconstructible from the cited literature without hidden uniformity claims.

10. **The retained coefficient and growing-pattern consequences are stated at
    their exact strength.** Corollary 6.3 takes the limit of the explicit
    coefficient `C_rho(k)` as the near-square aspect tends to one, obtaining
    `limsup_N delta_(Pi_N,k)/N^(k-1) <= C_1(k)` for each fixed `k`. Theorem 1.1
    now also records the immediate relative consequence of its absolute density
    estimate when `k! k^3=o(N)`. The proof notes that this regime satisfies the
    estimate's size hypothesis eventually, and the scope and conclusion delimit
    rather than contradict the new consequence.

11. **The terminal notation audit is closed.** Section 8's optimal-aspect
    constant is now `kappa=3-sqrt(5)`, distinct from both the Sós parameter in
    the introduction and the composition variable `alpha` in the boundary
    proof. The `A_m` inverse-position ledger now writes `A_m^(-1)` directly
    instead of using an undeclared `rho`, and identifies `6,12,...,6(m-1)`
    explicitly as peak positions rather than ambiguously as “values.”

12. **The delayed expansion audit has been exhausted.**  The exact normalized
    finite coefficient now yields a separate uniform growing-pattern corollary:
    for `k -> infinity` and `k=o(N^(1/2))`, the density-error prefactor is
    `14/3+O(1/k+k^2/N)`, improving the earlier coarse `7` to
    `14/3+o(1)` throughout that regime and identifying `k=o(N^(1/3))` as
    the subregime in which the absolute density error tends to zero.  The paper
    also gives a concrete standardization example, explicitly extends the
    odd-size key formulas to the unpaired color `0`, proves that its ordinate is
    nonintegral, and states that the final pattern-table multiplicities cover all
    24 four-point patterns.

13. **The square-profile growth rate now records the constants already present
    in its proof.**  For the witnesses `A_(m,q)`, the displayed formula gives
    `g_k(A_(m,q))=7k/6+O(1)`.  Conversely, `T_x+T_y<=2(k-2)` and
    `S>=-(k-1)` give `g_k(tau)<=(5k-1)/3`.  Proposition 7.3 therefore records
    the immediate bracket `7/6 <= liminf max(g_k)/k <= limsup max(g_k)/k <=
    5/3`, replacing a bare order-of-growth statement without claiming that
    either endpoint is sharp.

## Verification boundary

The manuscript proofs are self-contained. The standard-library validation suite supplies regression evidence only. It has 28 passing tests, including two checks targeted at the repaired Proposition 8.2 argument and one targeted at the quantitative Proposition 7.3 bracket:

- uniformity of the distinguished largest-row defect-one subclasses;
- exact equality between direct partial-row profiles and the complete composition/colour-word formula; and
- exact witness statistics and the upper bracket for `A_(m,q)` over `2<=m<=20` and `0<=q<=5`.

The packaged `BLL_COEFFICIENT_AUDIT.txt` is reproduced identically from the live
tree and a fresh source-ZIP extraction; direct enumeration agrees with the
exact profile formula for grid sides two through seven.

The submission source archive recompiles independently. The released PDF has 29 US-letter pages, 11-point source, one-inch margins, embedded fonts, no unresolved references or citations, no duplicate labels, and no overfull boxes. The submission-source ZIP and release checksums were regenerated from the current writing source and are byte-identical on repeated runs from unchanged source.

## Current-hash terminal refresh

The post-commit deterministic rebuild has SHA-256
`b8a4bf5c3b0c5bb28dd4b4f1e96d75142be2194575f930737d1ebf96dbc6cf38`
and 29 pages.  Fresh complete-paper technical, editorial/production, and
structural/tightness reviewers inspected that exact artifact.  They returned,
respectively, `strong_accept/no_revision` (high confidence),
`accept/no_required_revision` (`0.88`), and
`accept/no_required_revision` (`0.90`).  The optional suggestions—author
communication about the BLL coefficient, an algorithmic synopsis, sharper
constants, and larger-pattern extensions—do not repair an identified defect and
are dispositioned as external author action or future work.  No manuscript edit
followed these reviews.

## External gate

The author block, pre-revision mathematical content,
originality/non-simultaneous-submission status, BLL coefficient comparison,
no-funding/no-acknowledgment statements, and conflict declaration are
confirmed.  Approval by all authors of the exact revised candidate remains a
submission gate. External submission remains expressly unauthorized; no
upload, third-party communication, public release, or license acceptance may
occur until separate authority is given. See `AUTHOR_CONFIRMATION_REQUIRED.md`.
