# Structural recovery — generalized-rc2

## Status and identity

The structural worker `sa-2-c48b1aec` (delegation `deleg_48f61609`) stopped with a session-storage error before its final report. This parent-written recovery records verified mathematical evidence, **not a completed independent terminal review**.

Input: `2026-09-08-generalized-rc2/main.pdf`, 30 pages, SHA-256 `095cc3b35a28b10b7a8ef88f04a0117a7ca7e10e7a32d3ae703d88b1305dac13`. The complete-paper gate remains open; the frozen artifact is unchanged.

## Exact material gain: global k=6 aspect optimum in the completion class

Let rho=2−2sqrt(3)/3 and q*=(111+5sqrt(3))/60. For the prescribed-aspect assignment LP in the paper,

    min_(theta>0) q_6(theta) = q*,

with equality exactly at rho and its reciprocal. The normalized class constant is q*/34560 = (111+5sqrt(3))/2073600. This is a minimum over aspects **inside the paper's bounded-prefix/bounded-insertion two-sheet completion classes**, not over unrestricted permutations.

### Exact global lower bound

Three rational signed duals, each with l1 norm one and constant assignment marginals, give respectively

    L(theta)=8/5+1/(3theta),
    R(theta)=8/5+theta/3,
    S(theta)=12/5−(theta+1/theta)/5.

Thus q_6(theta)>=max{L(theta),R(theta),S(theta)} for all positive theta. On (0,1], L is strictly decreasing and S is strictly increasing; they meet at rho, where both equal q*. For theta<rho, L>q*, and for rho<theta<=1, S>q*. Inversion preserves the LP value (transpose the correction matrix and invert each pattern), proving the reciprocal statement for theta>=1. This proves the lower bound and confines equality to the two stated aspects.

The left dual is the equal-weight sum (weights 1/6) of patterns 135642,256314,364251,413526,521463,642135. The right dual is its inverse-pattern counterpart. The central dual has weight −1/10 at 123456 and 654321 and +1/10 at 136425,152463,253146,364251,413526,524631,625314,641352. Their exact incidence and parameter-coefficient conditions are checked in the recovered certificate.

### Attainment certificate

A centered 6x6 matrix D(rho) in Q(sqrt(3)) satisfies all 720 inequalities

    |h_(6,tau)(rho)−sum_i D(rho)_(i,tau(i))| <= q*.

It is recovered from 25 linearly independent active equations. The certificate records the explicit coefficients, not merely the active set or a solver status. Exact sign comparisons in Q(sqrt(3)) use rational squaring. At least one inequality is active, and the lower dual also attains q*.

The parent read the full verifier and executed:

    PYTHONDONTWRITEBYTECODE=1 python3 -B /home/jihoon/tmp/tasks/ssal-gen2-structural/verify_global_aspect.py

Exit 0, output `K6_GLOBAL_ASPECT_CERTIFICATE_OK`, rank 25, all 720 inequalities, 30 active rows at rho, centered primal matrix, three exact dual forms.

Durable evidence:

- `../structural-evidence-2026-09-08/k6_global_aspect_certificate.json`, SHA-256 `e2cff97da68d307128132027a292c3124e46e4a4a11daa31d4e6be4fb54ef9a6`.
- `../structural-evidence-2026-09-08/verify_global_aspect.py`, SHA-256 `127a9c19ca0712cc5e5ca1f49c42ed6cb0719fe0f0380e18b2326aded25c68ad`.
- Original generation/probe material under `/home/jihoon/tmp/tasks/ssal-gen2-structural/`.

The general prescribed-aspect realization theorem supplies all-size class attainment once the primal matrix is certified; the finite checker does not itself verify that theorem.

## Disposition

Accept this theorem-level gain for the writable successor. Replace the weaker active rational aspect6/7 example with the exact optimum; preserve its historical certificate in generalized-rc2. Add a concise two-dual intersection/monotonicity proof and an exact algebraic certificate path in validation, with source-bound alias/table checks and deliberate corruption checks. Rebuild, package and freeze a new candidate, then restart complete-paper technical/editorial and both qualitatively different expansion gates. Do not claim this failed worker fulfilled whole-paper review coverage.
