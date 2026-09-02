# Draft note to Beniamini, Lavee, and Linial — not sent

**Subject:** Exact coefficient check for the two-sided rotated-grid construction

Dear Drs. Beniamini, Lavee, and Linial,

We are preparing a manuscript on permutation-profile discrepancy that builds on
your two-sided rotated-grid construction in *How balanced can permutations be?*
(Combinatorica 45 (2025), Article 9; DOI
`10.1007/s00493-024-00127-x`). During an exact profile calculation we found a
coefficient discrepancy that we would value your checking before submission.

Under the square specialization, your
`ES^{±}(m)=P(epsilon) union P(-epsilon)` has the same coordinate orders as our
signed grid with keys

```text
K_X = (x, -c y, c),    K_Y = (y, c x, c),    c in {-1,+1}.
```

Thus both descriptions give the same finite permutation of size `N=2m^2` (up
to exchanging the two signs), and both use centered `l_infinity` discrepancy
from `binom(N,4)/24`.

Our exact profile formula gives

```text
delta(ES^{±}(m),4)
  = m^2(m^2-1)(16m^2-3)/144,       m=2,3,
  = 5m^2(m^2-1)(4m^2-9)/144,       m>=4.
```

Consequently its leading term is

```text
(5/36)m^6 = (5/288)N^3,
```

whereas Theorem 8 of the published article prints `(2/9)m^6`. As finite checks,
the exact discrepancies for `m=2,3,4` are `61/12`, `141/2`, and `1375/3`; at
`m=4`, the increasing-pattern count is `1040`. We also have a small
standard-library audit that directly enumerates the complete profiles for every
`2 <= m <= 7` and agrees with the exact formula.

Could you please let us know whether you agree that `5/36` is the coefficient
for the published construction, or whether we have missed a convention in the
comparison? We would be glad to share the derivation and audit output.

With best regards,

Jihoon Kim, corresponding author
on behalf of Seonghyeon Bak, Jihoon Kim, Geonwoo Kim, and Woojun Jeong

---

This is a local correspondence draft only. Sending it, selecting recipients,
and speaking on behalf of all authors require explicit author approval.
