# Independent red-team review: oriented 12/17-point completion

**Date:** 2026-09-08  
**Scope:** the proposed fixed-`k=4` oriented completion only; no extension to all `k`, no new construction, no full-suite rebuild.

## Identity and reviewed sources

- Candidate note: `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/review/2026-09-08-oriented-completion-candidate.md`
- Candidate SHA-256: `ad558c152b84adfc185706d49d45a61ebe0e2814089782e560ddcc07a7b15bf4`
- Frozen core proof: `2026-09-08-generalized-rc4/main.tex`, especially keys `241–250`, exact composition/color partition `881–970`, defect-two identity `990–1083`, and rectangular leading formula `1156–1184`.
- Frozen boundary/insertion proof: `2026-09-08-generalized-rc4/sharp_four.tex`, especially boundary proposition `90–256`, midpoint quadrature `275–321`, dimension search `323–346`, and uniform insertion expansion `366–466`.
- Corrected orientation evidence: `structural-evidence-2026-09-08/orientation/{color_words.py,polynomial_check.py,moment_rule.py,bond-polynomial-check.json,bond-moment-rule.json,bond-certificate.json}`.
- Scratch and disposable verification outputs: `/home/jihoon/tmp/tasks/ssal-oriented-completion-review/`.

The frozen source files, candidate, orientation scripts, certificates, and deterministic JSON outputs all passed the recorded SHA-256 check after replay. No paper, frozen proof, validation source, or Git file was changed.

## Exact checks

### 1. Corrected four-pattern leading identity

`polynomial_check.py` replay passed exactly:

- 24 patterns;
- aspect Laurent powers `-1,0,1`;
- all five eta coefficients `0,...,4`;
- 360 exact coefficient identities;
- no higher eta powers.

The enumerator at `color_words.py:20–71` checks every defect-two composition pair, every sign word, and every color word. My independent Fraction implementation in `independent_checks.py` reproduced the corrected identity at `eta=1/4` with maximum exact `h`-gap `0`.

The independent defect-zero/defect-one interface audit also found maximum sign-word variation `0` and maximum pattern variation `0` in both layers. Thus the row sign is absent from the clean term and from the one-pair terms; the first sign-sensitive layer is the mixed defect-two layer, exactly where the bond statistic `U` occurs.

For the actual period-eight word `(-,+,-,+,+,-,+,+)`, I counted finite-period sign words directly rather than replacing them by independent Bernoulli signs. The maximum centered defect-two error relative to `h/12` was:

| core side `m` | exact maximum error |
|---:|---:|
| 64 | `1961285/150994944` |
| 128 | `16162973/2415919104` |
| 256 | `131225933/38654705664` |

This halves at the expected rate. The residue-word argument in the candidate (`33–37`) is valid for fixed period `P`: for each prescribed residue word of length `p`, the count is `a^p/(P^p p!)+O_{P,p}(a^{p-1})`. The strict/weak period-block squeeze supplies the required uniform leading coefficient. It applies to all finitely many `k=4` compositions, so non-leading residue effects are `o(N^3)`.

### 2. Boundary and partial-row interface

The frozen boundary proof isolates the clean `(k,k)` partial-row term at `sharp_four.tex:147–172`; for `k=4` it is `q_{4,t}(b,R)/3`, with `t=tau(4)`. The `(k-1,k)`, `(k,k-1)`, and lower-degree rows are `o(1)` after division by `N^3`.

The oriented transfer has no new leading term:

- no coordinate tie: row signs are not consulted;
- one `x`-pair: the `K_X` color resolution is unchanged;
- one `y`-pair: multiplying the two colors by their fixed row signs is a bijection, leaving exactly two color choices for either requested pair order;
- all remaining sign-dependent terms have degree at most five in the side length and are `o(N^3)`.

The exact one-pair audit above verifies this for every composition and pattern. The candidate's assertion at `41` is therefore correct, but it needs to be promoted to a short lemma in an integrated proof rather than left as “carries over.” The prefix-discrepancy/Abel bounds in `sharp_four.tex:56–87` and `161–224` apply unchanged to the shifted midpoint row.

### 3. Arbitrary-slot insertion kernel

The frozen insertion proof at `sharp_four.tex:366–466` applies to the oriented keys at leading order. A one-insertion configuration contributing at order `N^3` has distinct old and inserted `x` and `y` coordinates, so neither the old `Y` tie-break nor the row sign is consulted. Its kernel is exactly

\[
K_\tau(u,v)=\frac1{36}\sum_{i=1}^4B_{i-1}(u)B_{\tau(i)-1}(v)-\frac1{144}.
\]

Coordinate collisions, partial-row use, and two-or-more-insertion configurations are lower order. For arbitrary slots, the old rank differs from the macro-coordinate representative by `O(a+b)=O(\sqrt n)`; moving across one old rank affects at most `O(n^2)` four-subsets, hence the total movement error is `O(n^{5/2})=o(n^3)`. This remains true when slots lie inside coordinate blocks. No oriented leading insertion term is missing.

The required limiting formula is consequently

\[
\frac{\#_\tau-\binom N4/24}{N^3}
=\frac{h_{4,\tau}(\theta,\eta)}{96}
 +\frac{q_{4,\tau(4)}(b,R)}3
 +\sum_jK_\tau(u_j,v_j)+o(1).
\]

The proof repair is to state this oriented corollary and explicitly quantify fixed insertion count, fixed period, bounded prefix discrepancy, and uniformity over all slots.

### 4. Root/moment rule, masses 12 and 17

Using the candidate's `D_int` and `C`, my exact check gives

\[
AD=C/32,\qquad P Q P=C/64=-\frac38D_{\rm primal},
\]

with zero maximum entrywise residual. The primitive cubic coefficients reconstructed from the Newton formulas match every polynomial in `bond-moment-rule.json` exactly.

For all four cubics, the proposed common intervals have the same exact endpoint signs:

| interval | endpoint signs for every cubic |
|---|---|
| `(1/10,1/5)` | `- , +` |
| `(2/5,7/10)` | `+ , -` |
| `(3/4,19/20)` | `- , +` |

All endpoints are non-roots. Hence each interval contains one root, the three intervals are disjoint, and every cubic has exactly three distinct roots in `(0,1)`. The even list has 12 points (three roots at each of four `u=i/3` values); appending the neutral `G_2/G_3` rule adds five points, giving 17 for odd sizes. The neutral five-point rule has zero centered insertion moment by the exact `G_2` and `G_3` identities.

The stored replay `moment_rule.py` reports `mass 12 valid True`; my independent check reproduces the mass, polynomial ledger, matrix identities, and endpoint signs.

### 5. Exact ledger and dual

For the 10-pattern dual in `bond-certificate.json`, my exact audit found:

- primal total, every row sum, and every column sum: `0`;
- primal maximum residual: `q=1/2`;
- dual `ell_1` norm: `1`;
- every position-value marginal: `1/8`;
- weighted statistics:
  \[
  W(1)=1/2,\quad W(T_x)=W(T_y)=3/4,\quad W(S)=1/8,\quad W(U)=1/4.
  \]

Therefore

\[
W(h(\theta,\eta))=\frac13+\frac{\theta+\theta^{-1}}{12}\ge\frac12,
\]

independently of `eta`, giving the normalized lower bound `1/192` in the stated fixed-period, fixed-aspect, bounded-prefix, bounded-insertion class.

The dual annihilates assignment sums represented by **total-sum-zero** matrices. It does not annihilate arbitrary uncentered assignment corrections. The clean row correction has total sum zero because `sum_t q_{4,t}=0`; the centered insertion matrix has total sum zero by the `PQP` identity. This interface is valid, but the integrated text must keep “total-sum-zero/centered” explicit.

Independently recomputing the limiting residual ledger gives the candidate's groups for `2304 L_tau`:

- `-12`: `1243,1324,2143,3412,4231`;
- `-8`: `4321`;
- `-4`: `2341,3421,4123,4312`;
- `0`: `1234,1432,2314,2431,3124,3214,4132`;
- `12`: `1342,1423,2134,2413,3142,3241,4213`.

All 24 patterns occur, and the maximum is `12/2304=1/192`.

### 6. Parity, dimension search, and fallback

The existing dimension-search proof at `sharp_four.tex:323–346` applies to the fixed irrational target `lambda=3-sqrt(5)`: it gives `a/b -> 1`, `r/b -> lambda`, and eventually `0<r<b`. The midpoint lemma at `275–321` then gives `q_{4,t}(b,R_{1/2}) -> 0` for every `t`. Reserving 12 points for even sizes and 17 for odd sizes makes `E=(N-m)/2` integral in both parities. The `r=0` and small-size fallback affects only finitely many `N`. The point count is exact.

## Verdict

**No counterexample or missing leading term was found. The corrected bond term is mathematically consistent, and the proposed asymptotic `1/192` construction is sound at the fixed-`k=4` integration scope.** The old mean-only model is not usable; the candidate correctly replaces it with `U`.

There is a **proof-completeness gap, not a mathematical leading-term gap**: the candidate currently delegates the oriented boundary and arbitrary-slot transfers to the standard-orientation proof with assertions. Those transfers are correct under the stated fixed-quantifier regime, but should be written as explicit oriented lemmas before being treated as a self-contained theorem.

## Required repairs before integration into the paper

1. State the fixed-period residue-word lemma with its quantifiers and apply it to every defect-two composition; explicitly require `P` fixed (or uniformly bounded), not `P=P_N` unbounded.
2. Add the two-line oriented defect-zero/one cancellation lemma and the uniform `O(b^5)=o(N^3)` remainder statement for all higher-defect partial-row classes.
3. State the oriented arbitrary-slot insertion corollary with fixed `M`, bounded-prefix constant, and the `O(n^{5/2})` movement bound.
4. Display the exact root endpoint sign table and the `AD=C/32`, `PQP=C/64=-3D_{\rm primal}/8` identities.
5. Use “total-sum-zero assignment matrix” consistently when invoking the ten-pattern dual; do not say it annihilates arbitrary assignment matrices.
6. Keep the scope boundary explicit: this is not an all-`k` construction, not a lower bound for arbitrary permutations, not a result for changing/unbounded periods, and not a finite-`N` inequality with constant `1/192`.

## Integration decision

**Ready for an integration decision, not ready for publication or theorem merge without the repairs above.** The active RC4 manuscript should remain unchanged until the parent decides whether to add this as a separate oriented completion class and incorporates the explicit lemmas plus the exact audit record.
