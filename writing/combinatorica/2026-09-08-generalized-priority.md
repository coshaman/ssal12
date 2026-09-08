# Current-primary-literature priority check: fixed-$k$ bounded insertions

**Date checked:** 2026-09-08 KST  
**Artifact:** active `writing/combinatorica/main.tex` and `sharp_four.tex`; candidate statement `2026-09-08-generalized-insertion-candidate.md`  
**Scope:** priority and consequential citation/framing only; not a correctness or terminal full-paper gate.

## Disposition

**No matched statement was found in the accessible checked material.** No retrieved source located here states the same finite, fixed-$k$ asymptotic optimization or its scoped converse. This is a bounded priority search, not a universal novelty guarantee; the full Seymour--Zaslavsky text was unavailable.

The claim being checked is substantially narrower than “moment/design methods give balanced permutations” and substantially different from permutation-limit feasible-region results. For each fixed $k\ge4$, it asserts an eventually all-size, $k$-dependent, nonconstructive family obtained from a near-square two-sheet BLL core plus a bounded-prefix partial row and at most $M_k$ unit point insertions, with
\[
\lim_{N\to\infty}\frac{\delta_{\Xi_N^{(k)},k}}{N^{k-1}}
 =\frac{q_k}{2k!(k-2)!},
\qquad
q_k=\min_{\sum_{ij}D_{ij}=0}\max_{\tau\in S_k}
 \left|g_k(\tau)-\sum_iD_{i,\tau(i)}\right|.
\]
The converse is only for the displayed square-aspect, uniformly bounded-prefix, uniformly bounded-insertion completion class. It is not a theorem about arbitrary permutations, arbitrary aspect ratios, unbounded insertion counts, growing $k$, or a global optimum.

## Source-by-source exact-scope comparison

### 1. Cooper--Dukes, arXiv:2608.05335 (current v1)

- **Primary URLs:** [arXiv record](https://arxiv.org/abs/2608.05335), [HTML](https://arxiv.org/html/2608.05335), [PDF](https://arxiv.org/pdf/2608.05335.pdf), [arXiv DOI](https://doi.org/10.48550/arXiv.2608.05335).
- **Record date:** v1 submitted 5 August 2026; the PDF is headed “August 7, 2026” and the manuscript date shown in the HTML is August 24, 2026.
- **Decisive primary excerpt (abstract):** “For $\sigma\in S_k$, the ‘fuzzy permutation matrix’ $P_\sigma^{\uparrow n}$ arises from combining all $\binom nk^2$ order-preserving embeddings of the $k\times k$ permutation matrix $P_\sigma$ into an $n\times n$ matrix. We define a fuzzy latin square as a linear combination of $n\times n$ fuzzy permutation matrices $P_\sigma^{\uparrow n}$ equaling a constant matrix.” The same abstract says the paper studies vector-space dimensions, four-term vanishing squares, and a computer-assisted classification of six-term non-vanishing squares.
- **Exact boundary:** Their objects are rational linear combinations of fuzzy matrices, permit mixed pattern lengths, and impose a matrix identity at a fixed ambient order. This is an algebraic/kernel and forcing framework. It does not state one finite permutation with the new $N^{k-1}$ profile error, a two-sheet completion with $O_k(1)$ insertions, the Bernstein moment right inverse, the row-term cancellation, or the LP value $q_k/[2k!(k-2)!]$.
- **Priority result:** no conflict. The active introduction already cites this paper and says it does not construct the finite all-pattern/all-size discrepancy family. That boundary should remain, and may be sharpened in the fixed-$k$ section to mention “matrix identities with rational mixed-length coefficients” explicitly.

### 2. Garbe--Král'--Malekshahian--Penaguiao, DOI 10.1017/S0305004124000380

- **Primary URLs:** [Cambridge article](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/dimension-of-the-feasible-region-of-pattern-densities/8310529D821B227293D30D36184F5024), [DOI](https://doi.org/10.1017/S0305004124000380), [EUROCOMB author version/abstract](https://journals.muni.cz/eurocomb/article/view/35599), [EUROCOMB PDF link](https://journals.muni.cz/eurocomb/article/download/35599/31476/58989).
- **Publication record:** Cambridge page gives online publication 9 January 2025, *Math. Proc. Camb. Philos. Soc.* 178 (2025), 1--14.
- **Decisive primary excerpt (abstract):** “We identify a larger set of permutations, which are called Lyndon permutations, whose pattern densities are independent, and show that the dimension of the feasible region of densities of $k$-patterns is equal to the number of non-trivial Lyndon permutations of size at most $k$.” The article's local-surjectivity statements are about realizing nearby vectors by a **permuton**.
- **Exact boundary:** this is a continuum feasible-region/dimension theorem for pattern densities. It supplies no finite-$N$ integer permutation, no rate at scale $N^{k-1}$, no prescribed BLL core, no bounded number of unit insertions, and no scoped minimax LP/converse. The fact that both arguments use finite-dimensional independence or a local surjectivity idea is not mathematical identity of scope.
- **Priority result:** no conflict. Keep the existing citation in the general related-work paragraph, but explicitly label it “permuton feasible-region dimension/local independence,” not a finite-profile or bounded-insertion predecessor. It should not be cited as proving the compact centered Bernstein-moment realization lemma.

### 3. Seymour--Zaslavsky, DOI 10.1016/0001-8708(84)90022-7

- **Primary/author URLs:** [DOI](https://doi.org/10.1016/0001-8708(84)90022-7), [Elsevier record](https://linkinghub.elsevier.com/retrieve/pii/0001870884900227), [Thomas Zaslavsky publication entry](https://people.math.binghamton.edu/zaslav/Tpapers/index.html) (entry `AvS`).
- **Bibliographic record:** P. D. Seymour and Thomas Zaslavsky, “Averaging sets: A generalization of mean values and spherical designs,” *Advances in Mathematics* 52 (1984), 213--240. The author publication entry confirms the title, journal, volume, pages, MR 85m:05031, and Zbl 596.05012.
- **Decisive available excerpt:** the author’s publication entry states: “Principal corollary: spherical $t$-designs of all sufficiently large sizes exist in all dimensions. The main theorem is the generalization to arbitrary path-connected topological spaces (generalizing the sphere) and any finite-dimensional family of continuous functions (generalizing polynomials of degree at most $t).”
- **Access limitation:** the Elsevier/ScienceDirect page timed out in this pass. The quoted statement is the author’s publication-list synopsis, not a read of the full primary theorem. Do not silently promote it to the exact hypotheses needed here.
- **Exact boundary:** this is the relevant classical foundation for finite equal-weight averaging/design existence. It does **not**, on the evidence retrieved here, directly establish the stronger lemma used by ssal12: a fixed even number of unit points giving every target in a compact centered matrix space; a product of one-dimensional Bernstein moment rules; a continuous local right inverse after centering; arbitrary insertion slots in the two total orders; distinct-coordinate perturbation; cancellation of the $N$-dependent partial-row term; or the odd neutral padding required to hit every integer size. Those are the tailored finite-permutation bridge and should remain attributed to the present work, subject to the theorem's own proof.
- **Priority result:** this is the one consequential missing attribution. If the fixed-$k$ theorem remains integrated, add Seymour--Zaslavsky to the active bibliography and cite it in the paragraph introducing “bounded moment realization,” with wording such as: “The existence of finite equal-weight averaging sets for finite-dimensional continuous function families has a classical topological precursor in Seymour--Zaslavsky; the product Bernstein map, compact-target right inverse, and insertion realization below are a more specialized construction.” Do not say that Seymour--Zaslavsky already proves the displayed insertion theorem.

## Other active-bibliography boundaries that matter

- **Beniamini--Lavee--Linial**, [DOI](https://doi.org/10.1007/s00493-024-00127-x), own the complete two-sided rectangular Erdős--Szekeres core, square setup, and fixed-$k$ lower bound. Only that core and lower bound are inherited from BLL. The general bounded-prefix boundary proposition is proved earlier in the present manuscript, not attributed to BLL; the new fixed-$k$ theorem builds on it. The bounded-prefix realization, insertion moment correction, scoped LP optimum, and converse must be distinguished from the prior core. The active literature record also flags the separate printed-coefficient correction; that is not a priority conflict with the new theorem.
- **Cooper 2004**, [DOI](https://doi.org/10.1016/j.jcta.2004.01.006), gives the generic transfer from interval discrepancy to fixed-pattern profile error. **Cooper 2005**, [DOI](https://doi.org/10.1016/j.jnt.2005.05.003), gives explicit Sós/arithmetic permutations at every order with logarithmic interval discrepancy. Together they are the correct every-order $O_k(N^{k-1}\log N)$ benchmark, not the new log-free, $k$-dependent bounded-insertion theorem.
- **Kurečka 2022**, [DOI](https://doi.org/10.1017/S0963548321000298), and **Král'--Lee--Noel**, [arXiv:2407.06869](https://arxiv.org/abs/2407.06869), are the relevant perturbative/forcing neighbors in the active record. The established boundary is permuton/infinitesimal composition and gradient analysis; neither source states a finite signed additions/holes kernel with a uniform $O(A^{k-1})$ remainder, an all-size unit-insertion family, or the present class lower bound. Keep them as qualitative perturbation context, not as prior finite constructions. **Král'--Pikhurko**, [DOI](https://doi.org/10.1007/s00039-013-0216-9), is qualitative four-point characterization only.
- The current active introduction already makes the main distinctions: finite simultaneous $\ell_\infty$ profile approximation versus quasirandom limits, and Cooper--Dukes' matrix identity versus finite discrepancy. The new fixed-$k$ paragraph should repeat only the two distinctions that a reader could otherwise miss: (i) the Seymour--Zaslavsky averaging/design precursor is not the insertion theorem; (ii) Garbe et al.'s local permuton dimension is not finite-$N$ profile control.

## Consequential changes only

1. **Add one active bibliography entry/citation:** Seymour--Zaslavsky, with the DOI above, at the first use of the moment/design precursor. This is attribution, not a transfer of priority.
2. **Tighten the fixed-$k$ framing by one sentence:** call the result “a specialized finite-permutation realization and scoped optimum,” and list the class restrictions (`a/b\to1`, bounded prefix, bounded insertions, arbitrary slots) adjacent to the theorem or its opening paragraph.
3. **Preserve/strengthen existing adjacent-work boundaries:** Cooper--Dukes = rational mixed-length fuzzy-matrix identities; Garbe et al. = permuton feasible-region dimension; Kurečka/Král'--Lee--Noel = qualitative or infinitesimal perturbation tools; Cooper = logarithmic every-order benchmark.
4. **Do not add claims of global optimality, arbitrary-aspect optimality, invention of Gauss quadrature/IFT, or effective bounds on $M_k$.** No additional source checked here supports any of those formulations.

## Residual uncertainty

The Seymour--Zaslavsky full primary text was not accessible in this bounded pass, so exact theorem hypotheses and cardinality wording still need verification before quoting a theorem number or asserting direct applicability. The priority conclusion is nevertheless stable: the author synopsis describes a much more general averaging principle, but none of the retrieved primary records states the specific bounded-insertion permutation theorem or its scoped LP constant. No manuscript, PDF, validation package, or shared document was edited; this report is the only durable project artifact created for the check.