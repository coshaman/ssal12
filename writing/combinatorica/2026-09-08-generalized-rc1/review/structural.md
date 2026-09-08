# Structural expansion assessment — frozen generalized-rc1

## Decision

**A material manuscript gain was found. Do not declare terminal structural closure.** The prescribed-aspect extension is sound after one explicit quantifier repair, and an exact fixed-aspect LP improvement exists for `k=6` at `theta=6/7` (also, by axis reversal, at `theta=7/6`). Integrating that result would require a new manuscript freeze and fresh complete-paper gates.

No active manuscript, validation source, PDF, or Git history was edited. The only durable project write is this review; all numerical intermediates are under `/home/jihoon/tmp/tasks/ssal-generalized-aspect/`.

## Frozen artifact and reading scope

I read the complete two active TeX inputs, not just the theorem/table:

- `main.tex` (1449 lines), SHA-256 `4d4dba27f51d1f66dacee90a5bfe4ee7e2b6e8b6f4856499c83c7abcb4abbf74`.
- `sharp_four.tex` (863 lines), SHA-256 `ddd0d5f0e80bc9637a721a9c908d5e4703a29a99fd98a6510ff95c946b5dee78`.
- Frozen PDF `main.pdf`, SHA-256 `28ca44ff4548fc7d4f5ab5a1ba201276cb9157b9c436b5aa2ab0a9e23739e6cf`.

I also read the current structural assessment, fixed-`k` candidate/review, improvement record, active exact-profile oracle, and existing `k=4,...,8` certificate record. The active exact-profile oracle is `ssal12/validation/profiles.py`, SHA-256 `5923de6387bc9ad027c6e9ace592b9b0c8e5f8503f2757e4f06fd02c41f162fa`; the existing certificate JSON is SHA-256 `83a7b81bff00843b88d3846bf442578487648a2322d0550ea5eff31d4de256a2`.

## Prescribed-aspect extension: independent proof and quantifier check

The active paper already proves the ingredients in the needed aspect-uniform form:

- `main.tex`, equations `h_{k,tau}(theta)` and `rectangular-leading`, give the exact complete-rectangle leading vector for every fixed `theta>0`.
- `sharp_four.tex`, Proposition `boundary-leading`, assumes only `a/b -> theta>0` and bounded prefix discrepancy.
- `sharp_four.tex`, Lemma `uniform fixed-k insertion expansion`, is stated for every fixed `theta>0`, with uniformity over bounded insertion lists, arbitrary slots, endpoints, and patterns.
- The compact centered moment realization and the finite-`k` LP argument do not depend on the square aspect.

For a fixed `theta>0`, the correct extension is

`q_k(theta) = min_{sum D_ij=0} max_tau |h_{k,tau}(theta) - sum_i D_{i,tau(i)}|`,

with limiting constant `q_k(theta)/(2 k! (k-2)!)`, for the explicitly scoped class in which `a/b -> theta`, the partial row has uniformly bounded prefix discrepancy, and at most `M_k` points are inserted while preserving the old two orders. This is a fixed-`k`, fixed-aspect completion theorem, not a global aspect or arbitrary-permutation optimum.

The every-size choice works without a density subsequence. Let `n` be the even old size after reserving the fixed insertion lists, put `E=n/2`, and choose

```
b = floor(sqrt(E/theta)),
a = floor(E/b),
r = E - a*b.
```

Then `b -> infinity`, `0 <= r < b`, and

`a/b = E/b^2 - r/b^2 = theta + O_theta(E^{-1/2})`.

For `r>0`, the existing ceiling selector `R={ceil(j*b/r):1<=j<=r}` is valid whenever `r<b`, and

`|R cap [z]| = floor(r*z/b)`,

so its prefix discrepancy is strictly less than one. The current square construction writes the stronger special-case fact `r<a`; a prescribed-aspect paragraph must replace that reliance by `r<b`. This matters when `theta<1`, because `r` can exceed `a` even though the selector remains valid.

Parity is sound: choose the realizing list size `m` even and the neutral odd list size `h` odd. For even `N`, use `n=N-m`; for odd `N`, use `n=N-m-h`. Both are even, and the same aspect choice applies. The bounded-prefix Abel estimate gives a uniformly bounded row matrix `E_n`; choosing the insertion target `-s_k P(D/A_k+E_n)P` remains non-circular because the bound is established for all sufficiently large old sizes before the fixed realizing list is selected. The row density need not converge: its bounded, possibly `N`-dependent contribution is absorbed by the moment correction.

For the lower bound, the insertion lemma and boundary proposition give, uniformly over the finite pattern set, `h(theta)/A_k` plus an `N`-dependent total-sum-zero assignment vector and `o(1)`. Applying the definition of `q_k(theta)` pointwise handles insertion locations and row terms with no limiting location or density. Thus the proof gives a valid `liminf >= q_k(theta)/A_k`, but only in the explicitly prescribed-aspect, bounded-prefix, bounded-insertion class.

**Proof recommendation:** the extension is supportable as a short corollary/remark, but it must state the new class and `q_k(theta)`, give the all-`N` dimension choice above, and replace the square-only `r<a` sentence by the selector fact for `r<b`. Do not append only a numerical aspect table.

## One bounded rational-aspect `k=6` probe

The probe reused the exact local oracle `rectangular_normalized_leading_coefficients(6, Fraction(theta))` from `validation/profiles.py`. `scipy.optimize.linprog` was used only to generate candidate primal/dual solutions. Every retained candidate was reconstructed with `Fraction.limit_denominator` and checked by exact rational arithmetic over all `720` permutations; the standalone certificate below rechecks the winning point without any floating-point solver.

The bounded rational probe included reciprocal points around the unresolved square neighborhood. Relevant candidate values were:

| `theta` | candidate `q_6(theta)` |
|---:|---:|
| `1/2` | `34/15` |
| `2/3` | `21/10` |
| `3/4` | `92/45` |
| `4/5` | `121/60` |
| `5/6` | `2` |
| `6/7` | **`419/210 < 2`** |
| `7/8` | `559/280` |
| `8/9` | `719/360` |
| `9/10` | `899/450` |
| `19/20` | `3799/1900` |
| `1` | `2` |
| `20/19` | `3799/1900` |
| `10/9` | `899/450` |
| `9/8` | `719/360` |
| `7/6` | **`419/210 < 2`** |
| `6/5` | `2` |
| `5/4` | `121/60` |
| `4/3` | `92/45` |

The sweep stopped after the exact improvement was isolated and certified. These values are not a claim that the displayed rational grid characterizes all aspects.

### Exact certificate at `theta=6/7`

Here `A_6=2*6!*4!=34560` and the exact optimum is

`q_6(6/7) = 419/210`,

with the following rational primal matrix (rows and columns indexed `1,...,6`):

```
D = [
 [-151/140,       0, -3301/6300,       0,       0, 2189/6300],
 [       0, 4931/6300,    -311/630, 2561/6300, -41/700, 299/1575],
 [-388/315,    -31/60, -1003/1050, -2399/6300, -7489/6300,       0],
 [       0, 2143/6300,        0, 5401/6300, -737/2100, 752/1575],
 [ 862/1575,    887/900,      0, 4367/6300,  551/6300, 2243/3150],
 [       0, 2599/6300,   -71/350, 2461/6300, -313/1260,       0]
].
```

The signed dual has weight `-1/10` on `123456` and `654321`, weight `+1/10` on each of

```
136425, 152463, 253146, 364251, 413526,
524631, 625314, 641352,
```

and zero elsewhere. Exact verification over all `720` patterns gives:

- `sum(D)=0`;
- every residual `h_{6,tau}(6/7)-sum_i D[i,tau(i)]` lies in `[-419/210,419/210]`, with maximum absolute value exactly `419/210`;
- dual `l1=1`;
- every position/value marginal is `1/10`;
- dual objective is exactly `419/210`.

The rational primal and dual therefore match, proving `q_6(6/7)=419/210`, not merely suggesting it numerically. The normalized constant is

`q_6(6/7)/A_6 = 419/7,257,600`.

The frozen square entry is `q_6(1)/A_6 = 2/34560 = 1/17280 = 420/7,257,600`. Thus the prescribed aspect improves the fixed-`k` `k=6` completion constant by exactly `1/7,257,600` (about `0.238%` relative), within the prescribed-aspect bounded-prefix/bounded-insertion class. It gives a corresponding asymptotic upper-bound construction for the global `delta_6(N)`, but it is not a global lower-bound optimum over arbitrary permutations, not a replacement for the `k`-independent primary family, and not an optimum over all aspects.

## Disposition of other structural leads

- **No mechanical `k=9` extension.** The exact `k=4,...,8` table and certificates were not mechanically extended. The new `k=6` aspect certificate is the material lead; it does not justify a larger-`k` table without a separate exact certificate.
- **Four-pattern contrast.** The existing four-pattern contrast is a real simplification for the `k=4` completion-class proof, but it does not affect the `k=6` aspect result. It is optional presentation work, not a reason to alter this assessment.
- **Old 16-block/Thue–Morse row.** Its exact `k=4` constant is worse than `1/144`; that disposes of that construction, not all boundary changes.
- **Mesoscopic grouped-pair direction.** The exact reoptimized four-pattern contrast is positive, so that tested direction cannot improve the leading constant. The purported single-insertion cancellation omitted coordinate collisions and is not usable; its kernel evidence remains quarantined.
- **Other nonseparable/joint-statistic changes.** They are already represented in the full-permutation LP. No separate mechanism or uniform-in-`k` conclusion was established.

## Required/optional changes before any new freeze

**Mandatory if the prescribed-aspect result is integrated or advertised:**

1. Generalize the fixed-`k` theorem's class from `a/b -> 1` to fixed `a/b -> theta>0` and define `q_k(theta)`.
2. Add the all-size choice `b=floor sqrt(E/theta)`, `a=floor(E/b)`, `r=E-ab`, with the `r<b` ceiling-selector proof and parity bookkeeping.
3. Add the exact `k=6, theta=6/7` primal/dual certificate to the durable validation package/data-availability record, or explicitly cite the accompanying certificate artifact rather than asserting that it is printed in the article.
4. State the scope boundary: fixed `k`, prescribed aspect, bounded prefix discrepancy, bounded insertions; no global aspect/permutation optimality and no claim that the primary `Pi_N` is replaced.
5. Rebuild, refreeze, and rerun the complete-paper technical, validation, and structural gates on the new hashes.

**Optional but worthwhile:** add one short remark that `theta=1` recovers the current theorem, axis reversal gives `q_k(theta)=q_k(1/theta)`, and no aspect optimization is claimed. Do not add the whole rational probe table to the manuscript; keep the full certificate in validation evidence.

## Evidence paths, commands, and hashes

Probe and exact certificate artifacts:

- `/home/jihoon/tmp/tasks/ssal-generalized-aspect/probe_k6.py`, SHA-256 `351f2d643f0d88f9b4556745af2c0737a8c794b65c8b93d729bf12f10871de55`.
- `/home/jihoon/tmp/tasks/ssal-generalized-aspect/k6_probe.json`, SHA-256 `e344df056e0e062a0467e269870c1aec139842980ba952cf1c517a0137034c0d`.
- `/home/jihoon/tmp/tasks/ssal-generalized-aspect/verify_k6_6_7.py`, SHA-256 `7579c46dbbb2b1726a967353835bfe67f9ec0cd99e96af331e8e2f3039f28dc0`.
- `/home/jihoon/tmp/tasks/ssal-generalized-aspect/k6_theta_6_7_certificate.json`, SHA-256 `28c75af9ca1ac6d09b8ebac4cf90a4f50904efb7ae66c8eb76ebd9286f98f513`.

Reproduction commands:

```bash
python /home/jihoon/tmp/tasks/ssal-generalized-aspect/probe_k6.py
python /home/jihoon/tmp/tasks/ssal-generalized-aspect/verify_k6_6_7.py
```

The standalone verifier output was:

```text
permutation_count: 720
sum_D: 0
primal_all_residuals_in_interval: true
primal_max_abs: 419/210
dual_l1: 1
dual_marginals: [1/10]
dual_objective: 419/210
all_checks_pass: true
```

The source/PDF/profile/certificate hashes above were obtained with `sha256sum`. A read-only `git -C /home/jihoon/paper_ssal/ssal12 status --short ...` showed the frozen snapshot paths as untracked in this workspace; no Git mutation was made.

## Remaining limits

The exact result is one prescribed aspect (plus its reciprocal), not a global minimization of `q_6(theta)` over `theta>0`; the bounded rational probe does not prove the best aspect. The extension proof should be integrated and independently gated before publication claims. The fixed-`k` construction remains nonconstructive and need not have rational or efficiently computable insertion coordinates. The frozen PDF still contains only the square-aspect theorem and its square table. Because a real manuscript improvement was found, this review is an expansion finding, not terminal closure.
