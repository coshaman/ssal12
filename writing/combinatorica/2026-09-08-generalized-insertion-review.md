# Review: generalized square-aspect bounded insertion candidate

**Candidate reviewed:** `2026-09-08-generalized-insertion-candidate.md`  
**SHA-256:** `12c71e0e573e66a6dd4cf15073319873d13f7761174d0a37e4216bcb1744406c`  
**Review status:** independent proof assessment; no candidate, manuscript, or other report edited.

## Verdict

No counterexample or missing leading term was found. The candidate is mathematically sound as an **asymptotic, fixed-k, nonconstructive existence theorem**, provided “square-aspect bounded-insertion class” is stated precisely: two-sheet cores with `a/b -> 1`, one partial row with a uniform prefix-discrepancy bound, and at most `M_k` insertions preserving the old two orders. It does **not** establish the original explicit, `k`-independent universal family or global optimality over all permutations.

The theorem's constant is correctly
\[
q_k/A_k,\qquad A_k=2k!(k-2)!.
\]
The listed values for `k=4,...,8` agree with the stated constants.

## Checks

1. **LP quotient and quantifiers.** The assignment vectors `D -> (sum_i D_{i,tau(i)})` form a finite-dimensional closed subspace. Restricting to `sum D=0` is exactly the centered assignment space; an `l_infinity` minimizer exists, and `PDP` can be used without changing any assignment sum when `sum D=0`.

2. **Neutral quadrature.** Rounded positive `k`-node Gauss weights can be corrected by moving `k-1` nodes: the Jacobian for moments `1,...,k-1` is a nonzero scaled Vandermonde. The degree-zero equation follows from the weights summing to one. This works for every sufficiently large integer list size, including odd sizes, and leaves all support nodes in a fixed interior compact set.

3. **Moment-map rank.** For the neutral product list, moving one copy at each support pair gives derivative vectors `B'(x_i) (P B(y_j))^T`. The `B'(x_i)` span the zero-sum hyperplane (a degree-`k-2` derivative cannot have `k` distinct zeros unless it vanishes), and the `P B(y_j)` also span it because the Bernstein evaluation matrix is invertible. Hence the derivative surjects onto `V={T:T1=0,1^T T=0}`. The inverse-function theorem plus replication realizes every compact `K subset V` with one fixed finite list size. An even replication count and a separate odd neutral product give both parities.

4. **Insertion normalization.** For one insertion, the collision-free contribution is
\[
\sum_i B_{i-1}(u)B_{\tau(i)-1}(v)/((k-1)!)^2.
\]
Subtracting the final uniform target contributes `1/(k!(k-1)!)`; this is exactly an assignment sum of the centered moment matrix divided by `s_k=((k-1)!)^2`. Two-or-more-insertion configurations are `O_{k,M}(n^{k-2})`.

5. **Collisions and partial row.** With `a,b` comparable and `r=O(b)`, configurations involving an old coordinate collision or a partial-row point are bounded by
\[
O_k(a^{k-2}b^{k-1}+a^{k-1}b^{k-2}+a^{k-2}rb^{k-2})
 =O_k(n^{k-3/2}),
\]
which is `o(n^{k-1})`. The integer binomial approximations are uniform in the macro-coordinate, including endpoints if written as uniform absolute errors rather than “relative errors.” Thus no extra insertion/partial-row leading term survives.

6. **Row term and parity.** The boundary proposition gives the only nonuniform row term as `2q_{k,t}(b,R)/(k-1)!`. Abel summation gives a `k`-dependent uniform bound under bounded prefix discrepancy, and `sum_t q_{k,t}=0` by Vandermonde. Therefore the row term is an assignment correction from a total-sum-zero matrix `E_N`. Choosing the insertion target `-s_k P(D/A_k+E_N)P` cancels both the fixed square profile and the possibly nonconvergent row term. Reserving an even realizing list for even `N`, and that list plus an odd neutral list for odd `N`, has no circular dependence because the row bound is independent of the reserved count.

7. **Lower bound.** Any family in the scoped class has leading vector `g_k/A_k` plus an `N`-dependent centered assignment vector and `o(1)`, uniformly over the finite pattern set. The definition of `q_k` gives the claimed `liminf >= q_k/A_k` even when insertion locations and row terms do not converge.

## Required repair before journal integration

The candidate's Section 2 should promote the arbitrary-slot uniformity from an assertion to an explicit lemma for general fixed `k`. The current sharp-four lemma's slot-movement estimate is written only for `k=4` and cannot be cited verbatim. Repair either by direct rank counting, or by observing that moving one insertion across `d=O(sqrt n)` old elements changes at most `O_k(n^{k-2})` subsets per crossed element, hence `O_k(n^{k-3/2})`; then add the displayed collision/partial-row bound and a uniform absolute binomial estimate. Also define the lower-bound class and its allowed row/core geometry explicitly, and state that the inverse-function-theorem construction is nonconstructive (not rational-coordinate or algorithmically explicit).

## Integration recommendation

Worth integrating only as a separate fixed-`k` asymptotic theorem after that repair and a self-contained statement of the scoped class. It should not be merged into the paper's primary theorem, should not be advertised as the unchanged universal `Pi_N`, and does not close the manuscript's broader optimality questions.
