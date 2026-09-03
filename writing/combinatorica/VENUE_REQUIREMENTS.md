# Venue requirements: Combinatorica

Checked: 2026-09-03 KST.

Authoritative journal page: https://link.springer.com/journal/493/submission-guidelines

Authoritative instructions PDF: https://media.springer.com/full/springer-instructions-for-authors-assets/pdf/95445_1085900_493_CCA_Instructions_to_authors_20240627.pdf

Current society submission page: https://combinatorica.hu/#submit

Authoritative aims and scope: https://link.springer.com/journal/493/aims-and-scope

## Target decision

Combinatorica remains the strongest credible primary target.  The paper closes
an exponent question posed by a paper in this journal, and the journal's scope
explicitly emphasizes general techniques, unifying principles, and explicit
constructions.  Journal of Combinatorial Theory, Series A is a credible lateral
fallback, but not a better first target on the present evidence; its live
submission contract must be checked separately before any retargeting.  Broader
generalist venues would require a substantially broader consequence, while
probability/computing-centered alternatives fit the paper less directly.

## Enforced in this directory

- 11-point LaTeX.
- US letter paper.
- One-inch margins.
- At most 30 pages.
- Brief abstract.
- Section-based decimal theorem numbering.
- Plain, low-dependency LaTeX without custom fonts or a nonstandard journal class.
- Clear motivation, background, ownership of the Beniamini--Lavee--Linial core, and exact references.
- Accessible presentation for non-specialist readers; the instructions say clarity is paramount.
- Fit to the journal's emphasis on general techniques, unifying principles, and explicit constructions in combinatorics.
- Running title under 35 characters: `Near-Balanced Permutations`.
- MSC codes and author affiliations/e-mails included.

## Published-paper convention check

A separate current length sample used the first 25 articles listed under
"Published: 2026" on the journal's society page and inspected the publisher
PDFs, not landing-page estimates.  Production page counts were
`41,31,39,19,37,24,26,31,25,30,12,25,16,20,33,29,31,8,32,34,31,32,21,16,20`:
median 29, mean 26.52, interquartile range 20--32, and range 8--41.  These are
publisher-layout pages and therefore not a substitute for the 30-page
submission rule.  They do show that the present 29-page, author-formatted
candidate is ordinary in reading burden while retaining one page of revision
slack.

Fourteen complete, published Combinatorica PDFs were inspected on 2026-09-02,
not merely their web landing pages.  The sample spans 2025--2026 articles of
9--35 production pages and includes the direct predecessor:

- https://doi.org/10.1007/s00493-024-00127-x
- https://doi.org/10.1007/s00493-024-00130-2
- https://doi.org/10.1007/s00493-025-00148-0
- https://doi.org/10.1007/s00493-025-00151-5
- https://doi.org/10.1007/s00493-025-00156-0
- https://doi.org/10.1007/s00493-025-00165-z
- https://doi.org/10.1007/s00493-025-00180-0
- https://doi.org/10.1007/s00493-025-00181-z
- https://doi.org/10.1007/s00493-025-00185-9
- https://doi.org/10.1007/s00493-025-00187-7
- https://doi.org/10.1007/s00493-026-00200-7
- https://doi.org/10.1007/s00493-026-00209-y
- https://doi.org/10.1007/s00493-026-00216-z
- https://doi.org/10.1007/s00493-026-00223-0

The following counts separate stable author-controlled conventions from optional
or production-added material:

- all 14 print an abstract, numbered references, every author's e-mail and
  affiliation, and one designated corresponding author;
- none prints an ORCID string in the PDF;
- 7 print keywords and 6 print MSC codes, but the journal's own final-version
  instructions explicitly request MSC codes, so this manuscript retains both;
- 12 have acknowledgments, 7 a funding line, 4 a data-availability line, 2 a
  competing-interest line, and none a CRediT-style author-contribution section;
  these are included only when factually applicable, not as empty boilerplate;
- theorem numbering varies between global and section-based schemes, while the
  official instructions prefer the section-based double-Arabic scheme used here;
- reference lists are numbered, but ordering varies (including alphabetical and
  citation-order examples).  This manuscript keeps its alphabetical list and
  presents multi-reference citation clusters in increasing numeric order.

All 14 also print `ORIGINAL PAPER`, journal/volume/article metadata, DOI,
received/revised/accepted dates, copyright or licence text, running headers,
page furniture, and a publisher's note.  Those are production metadata and must
not be fabricated in a submission manuscript.  Likewise, the Springer `B`
corresponding-author glyph is production typography; the submission uses an
ordinary asterisk.  The abbreviated title is recorded here for the final-version
workflow rather than forcing a nonfunctional journal running head into the vanilla
`article` class.

The manuscript therefore keeps the author-controlled elements visible in actual
papers: title and author line, numeric affiliations, every author's named e-mail,
an explicit corresponding author, abstract, keywords, MSC, double-Arabic theorem
numbering, and numbered references.  Equal-contribution notes are retained because
they are confirmed article-specific metadata even though none of the 14 sampled
papers needed such a note.  Authenticated ORCIDs belong in EditFlow metadata, not
selectively in the PDF.  The concise `Data availability` sentence is retained to state explicitly that
no dataset exists and that the auxiliary finite computations are not premises
of the proofs; it makes no artifact-availability claim.

## Submission-system facts

The journal uses EditFlow: https://ef.msp.org/submit/combinatorica

The preparation here does not authorize an external submission. Originality, simultaneous-submission status, author approvals, funding/conflict statements, and publication/license decisions remain author-controlled.

## Internal skeptical-referee checklist

Combinatorica does not publish a conference-style numerical rubric or a
`strong accept` category.  The following is therefore an internal acceptance
test, not an official journal policy.

- **Significance and fit:** the paper should solve a stated problem at the
  journal's level and expose a reusable mechanism, not merely improve a
  constant or report a computation.
- **Novelty boundary:** every inherited construction and theorem is credited;
  terminology-diverse searches find no prior all-size log-free result,
  exact profile formula for every complete two-sheet rectangle, fixed-aspect
  optimization, or all-size aspect-optimal completion.
- **Correctness and proof coverage:** every theorem, asymptotic passage,
  normalization, edge case, and finite calculation needed by the claims is
  proved in the manuscript; computation is corroboration rather than a premise.
- **Exposition:** the abstract is brief, the main result and contribution
  hierarchy are visible early, definitions precede use, and a non-specialist
  combinatorics reader can recover the proof strategy.
- **Scholarly style:** no workflow commentary, generic filler, fabricated
  novelty claim, fake quotation, or reviewer-directed phrasing remains; prose
  is specific to the mathematics rather than templated or AI-like.
- **References:** direct predecessors and adjacent quasirandomness, forcing,
  feasible-region, and fuzzy-permutation work are cited with exact stable
  identifiers, and the published coefficient comparison states a common
  normalization and an independently checkable finite formula.
- **Submission integrity:** page limit, geometry, theorem numbering,
  bibliography, fonts, PDF rendering, and fresh-source recompilation pass;
  author-only declarations remain explicit gates rather than placeholders.
