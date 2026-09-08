# Current-artifact structural assessment — 2026-09-08

## Decision state

**Subsequent user decision:** Jihoon approved integrating the general fixed-k theorem and simpler four-pattern proof within the 30-page target. Execution is tracked in `IMPROVEMENT_2026-09-07.md`; do not ask for this scope decision again. The assessment below records the evidence leading to that choice, not a completed integrated-paper gate.

The delayed RC4 expansion was incomplete, not a clean terminal gate. Its missing report is now recovered with its limitations in `2026-09-07-rc4-expansion-structural.md`. No active manuscript, PDF, validation package, or Git history was changed during this reconciliation. The earlier global “done” assessment is withdrawn.

The material decision now is publication scope: integrate a new general fixed-k bounded-insertion theorem into the already 30-page ssal12 paper, or keep that development in a separate note while limiting this submission's revision to the simpler four-pattern proof. Integration would require rebalancing secondary material and restarting complete-paper gates on a new artifact, not just appending an LP table.

## 1. Exact larger-k LP values: accepted finite result

The square-aspect additive correction problem is

    q_k = min_(sum D=0) max_tau |g_k(tau)-sum_i D_i,tau(i)|.

A parent solver-free checker verified rational primal feasibility and a matching signed dual over all 46,224 permutations in S_4 through S_8, using the active normalized profile formula independently of the worker's LP generator. Both a centered primal perturbation and a dual perturbation were rejected.

| k | q_k | q_k/[2 k! (k-2)!] |
|---:|---:|---:|
| 4 | 2/3 | 1/144 |
| 5 | 5/4 | 1/1152 |
| 6 | 2 | 1/17280 |
| 7 | 62/21 | 31/12700800 |
| 8 | 109/28 | 109/1625702400 |

These are exact LP optima, not automatically permutation upper bounds. The realization bridge has now been developed separately: rounded Gauss weights plus a Vandermonde implicit-function argument give equal-weight neutral rules; a product-rule moment-map submersion realizes any bounded centered correction by a fixed finite unit list. This can cancel the existing general fixed-k boundary term separately at each N, with a fixed parity adjustment.

`2026-09-08-generalized-insertion-candidate.md` gives the proposed all-size theorem. Independent review of its first hash found the argument sound within the stated square-aspect, bounded-prefix, bounded-insertion class, but required an explicit general-k uniform slot lemma and class definition. The parent supplied these repairs. The review is hash-bound to the earlier note, not a fresh complete-paper review of an integrated theorem. This is fixed-k asymptotic existence, not the original explicit k-independent Pi_N, not a small insertion-count construction, and not a claim of globally optimal constants.

## 2. Four-pattern contrast: accepted simplification opportunity

Define the unnormalized contrast

    C4(L) = -L_1243 + L_1423 + L_3241 - L_3421.

Its position/value incidence matrix is zero, so it annihilates every additive correction, including all bounded-insertion moment corrections and every boundary term depending only on tau(4). The local statistics are:

| pattern | T_x | T_y | S=sum_i H_i V_i | coefficient |
|---|---:|---:|---:|---:|
| 1243 | 1 | 1 | 1 | -1 |
| 1423 | 1 | 1 | 0 | +1 |
| 3241 | 1 | 2 | 0 | +1 |
| 3421 | 1 | 2 | 1 | -1 |

Thus the T_x and T_y contractions vanish separately and the S contraction is -2. The existing general-aspect leading formula therefore gives C4(L)=1/36 at **every fixed aspect**. Since its coefficient l1 norm is four, max|L_tau|>=1/144. This replaces the current seven-pattern 1/18 / l1=8 argument with a shorter certificate without changing the scope or constant. It has not yet replaced the active manuscript/validation seven-pattern contract.

## 3. Boundary candidate: exact non-improvement

The old 16-block Thue-Morse row has prefix discrepancy b/32, so it lies outside the uniformly bounded-prefix hypothesis. With a=b=16t, its order is 512t^2+16t. Exact sign/composition counting and block binomial polynomials give

    lim delta_4/N^3 = 1277/73728 > 1/144,
    lim C7/N^3 = 2039/36864.

The exact finite polynomial certificate, four direct small-case comparisons, all 30 rank-mask checks, and two finite symbolic cross-checks are preserved. This disposes of that specific construction; it is not an impossibility theorem for all boundary changes.

## 4. Mesoscopic lead: reject the overclaim, preserve the kernel

The parent independently reconstructed all 24 continuum pair entries for the natural grouped H ordering by a different old-point order-volume enumeration; they match the worker's exact radical table. The seven-pattern contraction is negative, (sqrt(3)-2)/2. That fact alone is not a better construction.

The normalized four-pattern dual has contraction

    C4(B)/4 = (15+4sqrt(3)-12sqrt(2))/96 > 0

with the same pair direction B. Consequently, for beta>=0, even allowing **arbitrary reoptimized additive corrections**,

    max |core + beta B + additive|
      >= 1/144 + beta*(15+4sqrt(3)-12sqrt(2))/96.

So this particular grouped, parallel-self-pair direction cannot improve the constant in the leading-profile relaxation. Other microscopic layouts or neutral measures are not covered.

The worker's purported exact single-insertion formula omitted coordinate collisions. Direct exact enumeration refutes its assertion that the single-insertion seven-contrast vanishes: a 2x2 signed core with an insertion at (1/3,1/4) gives contrast 8. Further cases also disagree. This does not refute a possible asymptotic cancellation, but it invalidates the offered proof. `2026-09-08-structural-mesoscopic-resolution.md` is prominently annotated: its exact continuum kernels are usable, its claimed actual mesoscopic 24-vector limit is unverified pending missing remainder analysis. None of those claims entered the manuscript.

## 5. Other leads and limits

Joint-statistic changes already enter the full-permutation LP; a nonseparable correction needs a genuinely new mechanism. Finite enumeration does not supply a uniform-in-k expansion. The manuscript's proved growing-k regimes are unchanged; no stronger regime or impossibility theorem was established. Mesoscopic measures beyond the tested direction and growing-prefix rows remain research questions, not hidden premises of the current theorem.

## Evidence and identities

Durable scripts and certificates: `structural-evidence-2026-09-08/` (see its README). They concern the unchanged active sources:

- main.tex: `43bb2ca400c07cf09a04288091903eaf8ae27901170ea9c72d7c2f5791706111`
- sharp_four.tex: `b26abdd91cc9b1397de5755d6a2321771d36ea92dbb35831bdc88862b02a2892`
- main.pdf: `25a3f53638774edd6aa4f1df7362162bb567ade4a7b575f3f6d237606f90e197`

No claim of universal scientific saturation, publication readiness, journal acceptance, or fresh full-suite execution follows from these structural checks.
