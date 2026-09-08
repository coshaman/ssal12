# Near-balanced permutations: novelty, significance, and venue assessment

**Assessment date:** 2026-09-07 KST  
**Corpus/evidence cutoff:** live primary sources checked on the assessment date; no claim below is intended as a complete search of every 2026 preprint.  
**Local sources read:** `writing/combinatorica/main.tex` in full, including the introduction, all theorem statements, the bibliography, and `\input{sharp_four}`; `sharp_four.tex` in full; and the archived venue assessment at `archive/2026-09-02-pre-clean-submission/writing/revision/venue.md`.

## Decision in one paragraph

**Keep Combinatorica as the first submission target.** The manuscript's strongest defensible contribution is not a new quasirandomness definition, a new forcing set, or a new exact-balanced family. It is an explicit, single family `\Pi_N`, independent of `k` and defined for every size `N`, with a log-free `O_k(N^{k-1})` profile-discrepancy upper bound for every fixed pattern length, thereby closing the fixed-`k` exponent question left by Beniamini--Lavee--Linial (BLL). The exact rectangle profile, growing-`k` ranges, and all-size completion give the result enough breadth for a serious Combinatorica attempt. Journal of Combinatorial Theory, Series A is a credible stretch/lateral alternative, but the evidence does not justify retargeting upward before the pending four-point work and final proof validation are integrated. European Journal of Combinatorics, Electronic Journal of Combinatorics, and Combinatorics, Probability and Computing are reasonable lower-risk fallbacks if an editor regards the all-size completion as too construction-specific.

The separate worker's newly derived **`1/96` bounded-padding constant** could be a material `k=4` strengthening if it is integrated and independently verified. It is **not in the current checked manuscript and is not treated here as an externally verified theorem**. The current all-`k` theorem remains the primary venue argument.

## What the current manuscript actually contributes

The local source defines
\[
\delta_{\pi,k}=\max_{\tau\in S_k}\left|\#_\tau(\pi)-\binom Nk/k!\right|,
\qquad
\delta_k(N)=\min_{\pi\in S_N}\delta_{\pi,k}.
\]
Its central theorem gives an explicit family `\Pi_N`, independent of `k`, for every `N`, satisfying
\[
\delta_{\Pi_N,k}<\frac{14k^3}{3k!}N^{k-1}\qquad(2\leq k\leq N).
\]
Together with BLL's fixed-`k`, `k\geq4` lower bound, this yields
`\delta_k(N)=\Theta_k(N^{k-1})` for every fixed `k\geq4`.

The manuscript also proves, for the same family:

- an absolute density estimate uniform in the pattern, in the range `k=o(N^{1/3})`;
- relative density balance under `k!k^3=o(N)`;
- exact profile formulae for complete two-sheet `a\times b` rectangles;
- square-aspect optimality for the leading rectangle discrepancy for `k\geq5`;
- a distinct `k=4` optimal aspect `3-\sqrt5` (or its reciprocal), with current all-size upper constant `(1+\sqrt5)/192` for the separate `\Sigma_N` family;
- a finite-size completion and parity mechanism, rather than only a convenient subsequence; and
- structural perturbation/transport statements that explain why the cancellation survives padding.

The source correctly says that the `k=4` result is an **upper bound** for `\delta_4(N)`, not a proof of the sharp optimum for the minimization problem. It also correctly separates absolute from relative growing-`k` balance. Those qualifications should remain prominent: they prevent the paper from overclaiming a sharp all-size constant or a full growing-`k` threshold.

## Priority and novelty relative to the direct baseline

### Beniamini--Lavee--Linial is the direct predecessor

The published article is open access and identifies itself as **How Balanced Can Permutations Be?**, *Combinatorica* 45 (2025), Article 9, published 2 January 2025:

- Publisher article, abstract, theorem links, and full text:  
  https://link.springer.com/article/10.1007/s00493-024-00127-x
- DOI: https://doi.org/10.1007/s00493-024-00127-x
- arXiv record: https://arxiv.org/abs/2306.16954

The article's abstract says that it constructs `k`-balanced permutations for `k\leq3` subject to divisibility, proves nonexistence for `k\geq4`, proves an `\Omega_k(N^{k-1})` lower bound, and matches the order for `k=4` with an Erdős--Szekeres construction. In the full article, Theorem 6 is the nonexistence statement and Theorem 7 is the lower bound; Theorem 8 is the square two-sided Erdős--Szekeres calculation. The current local bibliography entry and the local citations to Theorems 6, 7, and 8 are correct.

The new paper's priority claim should therefore be narrow and explicit:

1. BLL own the exact-balance/nonexistence result and the lower-bound side.
2. BLL own the two-sheet Erdős--Szekeres rectangle and its `k=4` order matching on the square subsequence `N=2m^2`.
3. The present paper supplies the missing all-fixed-`k` upper exponent, with one `k`-independent explicit family and every integer `N`, and removes the logarithm from the all-size Sós/Cooper baseline.
4. The exact rectangle profile and the arbitrary-size completion are new supporting mechanisms, not claims that the BLL core construction was independently invented.

That is a real advance over BLL, but it is an exponent-and-uniformity advance rather than a new order of magnitude for `k=4` or a solution of the sharp minimization constant.

### The published BLL coefficient discrepancy

This is a source-level mathematical discrepancy, not a local BLL bibliographic typo. BLL Theorem 8 displays a leading square-grid term `2m^6/9` (their grid-side parameter is denoted `n` in the article). The current manuscript identifies the same finite order type through the two rotated grids and uses the same size `N=2m^2` and the same centered `\ell_\infty` statistic. Its exact count for `m\geq4` is
\[
\delta_{\mathrm{ES}^{\pm}(m,m),4}
 =\frac{5m^2(m^2-1)(4m^2-9)}{144}
 =\frac5{36}m^6+O(m^4)
 =\frac5{288}N^3+O(N^2).
\]
The local remark also records exact checks at `m=2,3,4` (`61/12`, `141/2`, and `1375/3`) and the `m=4` extremal count. An independent enumeration of the two signed coordinate-key orders reproduced those finite values and the `5/36` leading coefficient. Thus the discrepancy is not explained by changing from grid side to total permutation size: after `N=2m^2`, BLL's printed `2/9` corresponds to `N^3/36`, whereas the direct count gives `5N^3/288`.

The discrepancy changes a coefficient, not the `\Theta(N^3)` order and not the present all-`k` proof. The paper should retain the current cautious wording—“the published statement prints …; the same finite construction has …”—until BLL or the journal confirms whether the printed coefficient is an erratum. Do not present this correction as the main novelty.

## Terminology-diverse competition and what it does not do

The introduction's distinctions are substantively right. The following primary sources were checked to avoid calling all nearby work “balanced permutations.”

| Source | Actual result | Relation to this manuscript |
|---|---|---|
| J. N. Cooper, **Quasirandom permutations**, *JCTA* 106 (2004), 123–143. https://doi.org/10.1016/j.jcta.2004.01.006  (author-hosted paper: https://people.math.sc.edu/cooper/quasirandom.pdf) | Defines low interval discrepancy, proves equivalences with several asymptotic random-like properties including pattern statistics, and constructs strongly quasirandom product families. The construction section gives a recursive discrepancy bound and Corollary 4.4; it is not an every-size, all-`k` finite profile theorem of the present form. | Establishes the conceptual quasirandom-permutation baseline. The present paper's `\delta` estimate should be described as a quantitative finite consequence/bridge, not as a new definition of quasirandomness. |
| J. N. Cooper, **Quasirandom arithmetic permutations**, *J. Number Theory* 114 (2005), 153–169. https://doi.org/10.1016/j.jnt.2005.05.003  (author-hosted paper: https://www.math.sc.edu/~cooper/quasinumber.pdf) | Theorem 3.24 says that Sós permutations generated by irrationals with partial quotients bounded in average are “maximally quasirandom”; for the golden-ratio choice this gives `D=O(\log N)` at every size. | This is the correct all-size comparison: the current result removes the logarithm while controlling the full profile with one `k`-independent family. |
| D. Král’ and O. Pikhurko, **Quasirandom permutations are characterized by 4-point densities**, *GAFA* 23 (2013), 570–579. https://doi.org/10.1007/s00039-013-0216-9 | Proves an asymptotic 4-point characterization of quasirandom permutation limits. | A forcing/limit theorem, not a finite minimax discrepancy rate or an explicit every-size construction. |
| T. F. N. Chan et al., **Characterization of quasirandom permutations by a pattern sum**, *Random Structures & Algorithms* 57 (2020), 920–939. https://doi.org/10.1002/rsa.20956 | Characterizes quasirandomness through a pattern sum. | Again asymptotic/forcing-oriented; it does not give the present simultaneous finite `\ell_\infty` profile bound. |
| G. Crudele, P. Dukes, and J. A. Noel, **Six permutation patterns force quasirandomness**, *Discrete Analysis* 2024:8, 26 pp. Journal page: https://discreteanalysisjournal.com/article/122973  DOI: https://doi.org/10.19086/da.122973  arXiv: https://arxiv.org/abs/2303.04776 | Six pattern densities force quasirandomness in the limiting sense. | A small forcing family is not the same objective as making every pattern count close to uniform at each finite size. |
| M. Kurečka, **Lower bound on the size of a quasirandom forcing set of permutations**, *CPC* 31 (2022), 304–319. https://doi.org/10.1017/S0963548321000298 | Gives a lower bound for forcing-set size; the Cambridge page exposes the introduction and sections on perturbing the uniform permuton and linearly dependent polynomials. | Relevant to the forcing vocabulary, but not a competing construction for `\delta_k(N)`. |
| D. Král’, J.-B. Lee, and J. A. Noel, **Forcing quasirandomness with 4-point permutations**, arXiv:2407.06869. https://arxiv.org/abs/2407.06869 | Studies which 4-point pattern information forces the quasirandom limit. | A current preprint to cite for terminology and priority, but it does not supersede the finite all-pattern construction claimed here. |
| J. Cooper and P. J. Dukes, **Fuzzy latin squares and balanced permutation pattern statistics**, arXiv:2608.05335. https://arxiv.org/abs/2608.05335 | A 2026 preprint on linear combinations/matrix-lift identities for balanced pattern statistics. Its subject is close in language, but it is an algebraic/forcing classification rather than the present finite universal-family discrepancy theorem. | This is the most important latest terminology watch. The introduction should state the distinction plainly and keep the dated corpus boundary. |

The broader framework papers—Hoppen et al., *JCTB* 103 (2013), https://doi.org/10.1016/j.jctb.2012.09.003, and Garbe et al., *MPCPS* 178 (2025), https://doi.org/10.1017/S0305004124000380—concern permutation limits/regularity and feasible regions of pattern densities. They support the background but are not direct competitors to the finite construction.

## Significance: what is strong and what remains vulnerable

### Strong points

- **Directly answers a named question from the journal's recent predecessor.** This is stronger than an isolated constant improvement.
- **Closes the exponent for every fixed `k\ge4`.** BLL supplied the lower side for all fixed `k` but only a matching construction for `k=4`; the present all-size family supplies the upper side for each fixed length.
- **Uniformity is meaningful.** The same `\Pi_N` works simultaneously for all `k\le N`, rather than choosing a construction after seeing `k`.
- **Every-size completion matters.** Cooper's arithmetic route has a logarithmic discrepancy at every size; earlier product constructions naturally privilege subsequences. The mechanical-word boundary and parity treatment remove that restriction without losing the exponent.
- **The exact rectangle analysis explains the mechanism.** It is not merely a numerical search: the collision-layer cancellation, aspect optimization, and perturbation criterion give reusable structure.

### Realistic referee objections

1. **The result is exponent-optimal, not constant-optimal.** The leading constant for `\delta_k(N)` is not determined. For `k=4`, the current source explicitly proves only a construction upper bound; for `k\ge5`, it leaves sharp all-size constants open.
2. **The k=4 aspect result can be overread.** Optimizing the complete rectangle's leading vector does not prove that no non-rectangle or different completion has a smaller all-size constant.
3. **The growing-`k` ranges are one-sided.** `k=o(N^{1/3})` absolute balance and `k!k^3=o(N)` relative balance are guarantees for this family, not optimal thresholds for all permutations.
4. **The exact-profile material is technically dense.** A referee may view it as a long supporting calculation unless the introduction makes clear that it explains the first nonuniform collision layer and supplies the all-size completion's design principle.
5. **The `14/3` prefactor is not the headline.** It is useful quantitative information, but an editor should not be asked to accept the paper merely for a constant. The headline must remain “all fixed orders, all sizes, one explicit family, log-free optimal exponent.”
6. **The BLL coefficient discussion may distract.** It should be a carefully isolated source-normalization audit, not an adversarial correction claim.
7. **The new `1/96` value is pending.** If the other worker's bounded-padding proof integrates cleanly and survives independent checking, it materially improves the `k=4` all-size upper constant (relative to the current `(1+\sqrt5)/192` statement). Until then it should be labeled pending integration and not used as a venue premise.

## Same-venue exemplars and organization fit

Three actual *Combinatorica* papers provide a better fit comparison than prestige labels:

1. **Beniamini--Lavee--Linial (2025),** publisher page above. Its organization is a conventional introduction/contribution statement, preliminaries, exact small-order constructions, nonexistence for `k\ge4`, lower bounds, and the Erdős--Szekeres construction. The present manuscript can look like a natural follow-up if it explicitly credits the BLL core and states the missing upper-exponent question first.
2. **C. Even-Zohar, “Patterns in Random Permutations,”** *Combinatorica* 40 (2020), 775–804.  
   https://link.springer.com/article/10.1007/s00493-020-4212-z  
   The publisher abstract starts with the `k!` pattern-vector question and then develops a multi-component asymptotic analysis using symmetric-group representations and U-statistics. Its 30-page publisher article shows that a substantial pattern-profile analysis is within the journal's normal subject and reading scale.
3. **M. Rahman, B. Virág, and M. Vizer, “Geometry of Permutation Limits,”** *Combinatorica* 39 (2019), 933–960.  
   https://link.springer.com/article/10.1007/s00493-019-3817-6  
   The abstract presents a new limit theory for permutation-valued processes and a variational theorem for sorting networks. This is broader and more probabilistic than the current paper, but it demonstrates that a reusable structural mechanism—not only a short isolated lemma—is an accepted Combinatorica contribution.

A fourth useful same-venue check is **D. Bevan, “Intervals of Permutation Class Growth Rates,”** *Combinatorica* 38 (2018), 279–303: https://link.springer.com/article/10.1007/s00493-016-3349-2. Its abstract highlights a theorem that improves a prior threshold and refutes a conjecture through an analysis of expansions. That organization is close to the present “named problem → explicit construction/analysis → prior threshold closed” narrative.

The present author-formatted source is recorded locally as about 29 pages. That is compatible with these matched papers, but the paper should not be made longer merely to resemble publisher PDFs.

## Official submission format versus publisher layout

The live official **Instructions to Authors** PDF says:

- submit through EditFlow: https://ef.msp.org/submit/combinatorica;
- submission length must not exceed **30 pages in 11-point LaTeX on US letter paper with one-inch margins**;
- authors of longer papers are advised to submit a 30-page version with a link to a full arXiv version;
- include a brief abstract; section-based theorem numbering with double Arabic numerals is desirable;
- clarity, motivation, background, and exact references are paramount, with accessibility to non-specialists;
- on acceptance, provide final TeX/LaTeX, separate vector figures, each author's affiliation and e-mail, an abbreviated title of at most 35 characters, and MSC codes.

Sources:

- Official submission guidelines: https://link.springer.com/journal/493/submission-guidelines
- Official instructions PDF: https://media.springer.com/full/springer-instructions-for-authors-assets/pdf/95445_1085900_493_CCA_Instructions_to_authors_20240627.pdf
- Official aims/scope page: https://link.springer.com/journal/493/aims-and-scope
- Current EditFlow submission page: https://ef.msp.org/submit/combinatorica

The 30-page rule is an **author-format submission rule**, not a promise that the final Springer article will occupy 30 publisher pages. Final PDFs add running heads, DOI/license/copyright blocks, received/revised/accepted dates, page furniture, and journal typography; figures and production layout also change page count. Do not fabricate those fields in the submission source. Conversely, do not infer that a 31–40-page publisher article violates the submission rule. The local venue evidence sampled 14 published PDFs (including BLL) and found production lengths from 9 to 35 pages, while the author-formatted candidate remains within the separate 30-page gate.

## Venue comparison and recommendation

- **Combinatorica — recommended first target.** It has the direct BLL predecessor, the exact topic, and official instructions that explicitly value motivation, background, exact references, and clear general principles. The paper's combination of a named open exponent question, one all-size construction, and an explained cancellation mechanism is a credible fit.
- **JCTA — strongest stretch/lateral alternative.** Cooper's 2004 quasirandom-permutation paper is a direct subject precedent there, so the topic is not out of scope. Retarget only if the final `k=4` strengthening or another verified conceptual consequence makes the paper read as a broader advance in explicit quasirandom objects rather than primarily a completion of BLL. No acceptance probability is inferred from the venue name.
- **JCTB/RSA — plausible but less direct.** The cited papers in these venues emphasize permutation limits or quasirandom pattern-sum characterizations. The current paper is not primarily a limit theorem or probabilistic characterization, so these are not better first targets on the evidence collected.
- **CPC/EJC fallback.** The forcing-set and permutation-regularity literature shows a natural audience for a more specialized construction paper. Use one of these if the editor's objection is breadth rather than correctness; do not dilute the manuscript with unrelated applications merely to chase a broader venue.

### Recommended positioning sentence

> We answer the fixed-order exponent question left by Beniamini--Lavee--Linial: one explicit permutation `\Pi_N`, independent of the pattern order and available for every size `N`, achieves `O_k(N^{k-1})` simultaneous profile discrepancy for every fixed `k\ge4`, matching their lower exponent; the same construction gives explicit growing-order and exact-rectangle information.

That sentence owns the new part, credits the predecessor, and avoids the three vulnerable overclaims: first quasirandom permutation, sharp `k=4` minimax constant, and optimal growing-`k` threshold.

## Citation audit of the current local bibliography

The BLL title/authors/DOI and its local theorem locators were checked against the current `main.tex` and the live Springer article; the earlier local BLL typo is not present. Crossref/publisher metadata also match the remaining DOI title-author pairs for Chan et al., Cooper (JCTA), Cooper (JNT), Cooper (EJC), Garbe et al., Hoppen et al., Král’--Pikhurko, and Kurečka. The arXiv title/author records match the four preprint entries. The Crudele entry identifies the final journal paper but points to arXiv; adding the final DOI `10.19086/da.122973` would normalize the bibliography, but this is not a material correctness defect.

One genuine **locator** issue remains in the local source and should be corrected before submission: `main.tex` currently cites Cooper as “Theorem 4.1 and the proof of Proposition 4.4” for the finite profile estimate. The exact author-hosted final paper has **Definition 4.1**, **Propositions 4.2 and 4.3**, and **Corollary 4.4**; the asymptotic profile equivalences are in **Theorem 3.1** and its Section 3 propositions. This does not show the manuscript's estimate is false, but the cited labels do not identify the cited result in the checked source. Repoint the citation after confirming which quantitative chain is intended. No other material current citation defect was found.

## Bottom line and uncertainty

On the evidence checked, the manuscript is novel enough for a Combinatorica submission and has a credible significance story if the all-`k`, all-size theorem is kept primary. The priority claim is strongest as “closes BLL's fixed-`k` exponent question and removes the all-size logarithm with a single universal family,” not as a general first result on balanced or quasirandom permutations. The external BLL coefficient discrepancy is well-supported by the same-order-type identification and finite enumeration but should remain cautiously worded pending source-author confirmation. The `1/96` bounded-padding constant may improve the four-point case materially, but it is pending integration and independent verification. The main residual venue uncertainty is editorial judgment about whether the exact rectangle and completion machinery constitute a sufficiently reusable contribution beyond the exponent closure; that uncertainty favors trying Combinatorica first rather than claiming a stronger venue is clearly warranted.
