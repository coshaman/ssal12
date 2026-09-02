# Literature and priority record

Search date: **2026-08-30 KST**. Claims below are bounded to the public corpus searched on that date. Search snippets were used only for discovery; priority conclusions rely on primary papers, official publication pages, or author manuscripts.

## 1. Nearest prior work

### Beniamini–Lavee–Linial, *How balanced can permutations be?*

Published in *Combinatorica* 45 (2025), Article 9, DOI `10.1007/s00493-024-00127-x`.

- Definition 5.6 owns the full two-sided rectangular Erdős–Szekeres construction.
- Notation 5.1 defines the centred maximum profile discrepancy used here.
- Theorem 7 gives the fixed-`k>=4` lower bound of order `N^(k-1)`.
- Theorem 8 analyzes the square `k=4` construction and prints coefficient `2/9` against grid side.
- The present exact formula, under the same construction, grid-side parameter, centering, and norm, gives `5/36`. This is stated as a correction of a printed coefficient, not a claim about authorial intent.

Priority boundary: BLL own the core, square setup, and lower bound. This paper owns the balanced every-order completion, exact all-pattern rectangular formula, full aspect-dependent leading vector, corrected evaluation, square-extremizer analysis, growing-length bounds, perturbation criterion, and nonnegative fixed-offset limits.

### Cooper, *Quasirandom permutations*

*J. Combin. Theory Ser. A* 106 (2004), 123–143, DOI `10.1016/j.jcta.2004.01.006`.

- Theorem 4.1 and Proposition 4.4 transfer interval discrepancy `D(pi)` into fixed-pattern profile error `O_k((D+1)N^(k-1))`.
- Corollary 5.5 gives self-product constructions on powers of two with logarithmic interval discrepancy.
- Corollary 5.7 gives a logarithmic lower bound for interval discrepancy.

This is a generic discrepancy-to-profile route, not an exact analysis of the BLL family.

### Cooper, *Quasirandom arithmetic permutations*

*J. Number Theory* 114 (2005), 153–169, DOI `10.1016/j.jnt.2005.05.003`.

Definition 3.22 and Theorems 3.23–3.24 give explicit Sós permutations at every order with `D=O(log N)` under the stated continued-fraction condition. Together with the 2004 transfer theorem, this yields an explicit every-order `O_k(N^(k-1) log N)` profile benchmark.

Priority consequence: **explicit every-order quasirandomness is not new**. The quantitative advance here is the log-free exponent-optimal rate with explicit dependence on `k`, plus the exact, perturbative, and growing-length results.

### Cooper–Petrarca, *Symmetric and asymptotically symmetric permutations*

arXiv `0801.4181v1` (2008). It studies exact and asymptotic profile symmetry. It is a relevant terminology and objective predecessor, but does not contain the present rectangle formulas or rates.

### Král’–Pikhurko, *Quasirandom permutations are characterized by 4-point densities*

*Geom. Funct. Anal.* 23 (2013), 570–579, DOI `10.1007/s00039-013-0216-9`.

It implies qualitative all-fixed-pattern quasirandomness from 4-point convergence, but no additive `N^(k-1)` rate for this finite family.

### Kurečka, *Lower bound on the size of a quasirandom forcing set of permutations*

*Combin. Probab. Comput.* 31 (2022), 304–319, DOI `10.1017/S0963548321000298`.

Equation (2) gives an explicit composition formula for pattern densities in step permutons, and Lemma 5 plus the later gradient polynomials analyse infinitesimal perturbations of the uniform permuton. This is the closest first-variation predecessor; it does not give a finite two-sided additions/holes kernel with an `O(A^(k-1))` remainder.

### Král’–Lee–Noel, *Forcing quasirandomness with 4-point permutations*

arXiv `2407.06869v1` (2024). It develops infinitesimal elementary perturbations and perturbation gradients for 4-point forcing. Again qualitative and permuton-level, not a finite signed-cell transfer theorem.

### Crudele–Dukes–Noel, *Six permutation patterns force quasirandomness*

*Discrete Analysis* (2024), Paper 8, DOI `10.19086/da.122973`.

It improves the forcing-set side of qualitative quasirandomness. It does not supply finite additive rates or the exact profile analysis used here.

### Garbe–Král’–Malekshahian–Penaguiao, *The dimension of the feasible region of pattern densities*

*Math. Proc. Cambridge Philos. Soc.* 178 (2025), 1–14, DOI `10.1017/S0305004124000380`.

It concerns feasible regions and permutation limits, not exact finite profiles or explicit discrepancy rates.

## 2. Terminology-diverse searches

The final priority pass searched combinations of:

- balanced, symmetric, asymptotically symmetric, quasirandom, pseudorandom, low-discrepancy, Sós, arithmetic, and Erdős–Szekeres permutations;
- pattern profile, subpermutation counts, induced order types, pattern densities, permutons, forcing, and finite profile error;
- complete signed/two-sided rectangles, grids, products, blow-ups, colour perturbations, random jitter, tie breaking, collision graphs, and composition formulas;
- exact polynomial, binomial basis, defect two, leading coefficient, aspect ratio, rectangular optimization, and `2/9`, `5/36`, `5/288`, `(1+sqrt(5))/192`;
- sparse boundary, additions, deletions, holes, critical perturbation, first variation, prefix discrepancy, fixed offsets, and arithmetic subsequences;
- simultaneous or growing pattern length, factorial-preserving bounds, and relative profile balance.

Sources were followed through DOI records, journal pages, arXiv, DBLP, citing/cited-by trails, author manuscripts, and relevant 2024–2026 permutation-pattern publications.  A final reproducible arXiv grid issued 22 exact/synonym queries covering Erdős--Szekeres permutations, grid and geometric-grid patterns, inflations, profiles, binomial bases, collisions, U-statistics, Hoeffding methods, cluster methods, leading constants, rotated and signed grids, tensor products, order polynomials, and grid-class pattern counts.  The search recovered BLL and adjacent but nonoverlapping work on Young-tableau limit shapes, geometric-grid enumeration, permutation inflations, fast pattern counting, and pattern-containment complexity; it found no direct statement of the results below.  Three initial HTTP 429 responses were retried successfully, and the query/result ledger is retained under `/home/jihoon/tmp/tasks/hostile-novelty-grid/arxiv_api_results.json`.

No public source located in this bounded corpus states any of the following for the BLL two-sided rectangle/every-order completion:

1. the exact all-pattern bivariate composition/colour-word profile formula;
2. the full fixed-aspect leading vector or the golden-ratio `k=4` aspect optimum;
3. the `5/36` correction under BLL’s normalization;
4. the unique-negative square-extremizer theorem and parameter asymptotics;
5. a log-free every-order `O_k(N^(k-1))` theorem for one `k`-independent explicit family;
6. the relative `k=o(N^(1/4))` regime with error `O(k^4/N)`;
7. the two-sided necessary-and-sufficient critical perturbation criterion for additions and holes;
8. the exact nonnegative fixed-offset leading profile formula.

This is evidence of novelty within the searched corpus, not proof against unpublished, unindexed, misclassified, or later work.

## 3. Citation and wording rules

Use these boundaries in all public text:

- Attribute the complete signed rectangle to BLL.
- Say the present exact evaluation gives `5/36` rather than the coefficient `2/9` printed in BLL; do not speculate why.
- Do not claim that every-order explicitness is new.
- Distinguish Cooper’s interval-discrepancy benchmark from direct exact profile control.
- Distinguish qualitative permutation-limit/forcing theorems from additive finite rates.
- State the fixed-`k` extremal lower bound separately from growing-`k` upper results.
- Keep novelty statements dated and corpus-bounded.

## 4. Review criteria sources

The final skeptical-review rubric was derived from:

- Springer/Combinatorica instructions for authors: originality, clarity of presentation, accurate references, concise title/abstract/keywords, standard source preparation, declarations, and readable figures/tables;
- COPE Ethical Guidelines for Peer Reviewers: subject-fit, conflicts, evidence-based criticism, reference completeness, and separation of major validity defects from presentation issues;
- Wiley and Elsevier reviewer guides: originality/significance, method validity, conclusions supported by results, reproducibility, organization, language, tables/figures, and ethical disclosures;
- ACM pre-publication evaluation policy: correctness, relevance, novelty, and clarity.

These sources motivated separate mathematics, novelty/significance, exposition, editorial-fit, and artifact/reproducibility review lanes. They do not determine venue acceptance.

## 5. Terminal priority disposition

As of the dated search, no unresolved priority conflict is known. The nearest prior every-order rate has a logarithmic loss; the nearest qualitative forcing results have no finite additive rate; and BLL own the core but not the exact formulas and strengthened consequences established here. The manuscript’s contribution statement now reflects those boundaries.