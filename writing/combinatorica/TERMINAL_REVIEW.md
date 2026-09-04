# Terminal same-artifact review record

Date: 2026-09-04 KST
Target venue: Combinatorica

> Current frozen manuscript (2026-09-04): `writing/combinatorica/main.pdf`,
> 30 pages, SHA-256
> `68e7c9c977b736f96a2f924d54d1fb61f1b7437382f2c6bc2becf7f9aa4df42c`.
> Fresh complete-paper technical, editorial, and structural gates on this
> hash all returned `strong_accept` / `no_revision`. Older ledgers below
> remain historical and do not certify this hash.

## Historical immutable manuscript (superseded)

- PDF: `writing/combinatorica/main.pdf` at the 2026-09-03 freeze
- SHA-256: `b8a4bf5c3b0c5bb28dd4b4f1e96d75142be2194575f930737d1ebf96dbc6cf38`
- length: 29 pages
- page geometry: US Letter, 612 x 792 points
- source base commit: `7ab1a15ca75f95f736f4419108dd201e53d04dec`
- prefreeze package tree: `99e91cddf0e001d0f340b15508c248ef50de19ed`
- `main.tex` blob: `780024d0a505677b6c49c2c6553d9e6eadbffc30`
- `sharp_four.tex` blob: `cb44af58cf38a7ee0a4d5cc0b6ddbaf7af358150`
- `validation/test_validation.py` blob: `fcb76d84d40e1f5f8686c3a468b46c60d94aaf66`

The blind initial audit inspected the preceding 30-page PDF before this project’s
favorable review ledgers were read.  The initial PDF SHA-256 was
`5795ca90b91f7f61d2b8b3f795421ebf3ce935545987536b97ca60dc37042b6c`.
No manuscript edit has been made after the active candidate above was frozen.
A future manuscript edit or PDF hash change invalidates every terminal verdict
below.

## Changes made before the active freeze

The complete manuscript was read line by line.  Supported revisions:

- tightened and reorganized the quasirandom-permutation literature paragraph;
- separated the primary all-size contribution from the exact-profile and
  four-point consequences;
- stated conservatively that the main theorem, together with the
  Beniamini--Lavee--Linial lower bound, closes their fixed-pattern exponent
  question and removes the logarithm from Cooper’s all-size estimate;
- removed repeated explanations of the collision mechanism, exact rectangle
  formula, cancellation layer, and aspect dependence;
- deleted a three-row rational-approximant illustration explicitly described as
  unused in the proof;
- compressed the conclusion and declarations without deleting a proof step,
  displayed theorem formula, substantive theorem assertion, exact extremal
  table, finite BLL check, or reference; and
- strengthened Proposition 7.3 with the immediate quantitative consequence
  already present in its proof:
  `7/6 <= liminf max(g_k)/k <= limsup max(g_k)/k <= 5/3`.

The last item was found by the first structural-expansion terminal pass.  It
uses the displayed `A_(m,q)` witness formula for the lower endpoint and
`T_x+T_y <= 2(k-2)`, `S >= -(k-1)` for the upper endpoint.  Because it was a
manuscript edit, every verdict on the prior 29-page PDF with SHA-256
`54640f7c7ae11a44f7881710ee4ae2fa8b04b003114156d5513bc8738b4d1997`
was discarded and all complete-paper gates were restarted.

## Length and scope decision

The current Combinatorica instructions impose a 30-page ceiling including
front matter, references, figures, and tables, with at least 11-point type,
US-Letter paper, and one-inch margins.  The active candidate is 29 pages and
uses the prescribed geometry.  A representative sample of 25 recent published
Combinatorica articles had median 29 pages, mean 26.52, interquartile range
20--32, and range 8--41; this is context, not a target substituted for the
official ceiling.

The one-page reduction from 30 to 29 came from redundant prose and the unused
illustration, not typography or proof deletion.  Sections 7--8 remain roughly
17 pages because they contain distinct, load-bearing results: the exact
composition/colour-word formula, the defect-two local ledger, square extrema,
fixed-aspect optimization, the exact four-point square profile and BLL
comparison, shifted mechanical selectors, boundary quadrature, bounded-type
rotation, deterministic dimension selection, and even/odd all-size limits.
Deleting or relocating these arguments would weaken self-containedness and
proof auditability.  No further compression identified in the audit was both
material and genuinely lossless.

## Prefreeze verification

- `build.sh`: `BUILD_OK pages=29`; no overfull boxes, duplicate labels,
  unresolved references, or unresolved citations.
- Live standard-library validation: 28 tests passed.
- Fresh validation-source extraction: the same 28 tests passed.
- New targeted regression: exact `A_(m,q)` witness statistics, displayed
  formula, positivity, and upper bracket for `2 <= m <= 20`, `0 <= q <= 5`.
- Dedicated BLL audit: passed live and from the fresh archive; direct geometric
  profiles match the exact formula for side lengths two through seven.
- The submission source archive compiles independently to a 29-page US-Letter
  PDF.
- Writing packaging was run twice with identical hashes; validation packaging
  was run twice with identical hashes.
- Release and working manuscript PDFs are byte-identical.
- Every font is embedded, Ghostscript parses the release PDF, and no raster or
  embedded-file dependency is present.
- All 29 release pages were rendered and inspected; pages 16--18 were also
  inspected individually after the Proposition 7.3 strengthening.  No clipping,
  overlap, malformed equation/table, bad page break, bibliography truncation,
  or incomplete final page was found.
- `git diff --check` passed.

Release hashes:

- `manuscript.pdf`: `b8a4bf5c3b0c5bb28dd4b4f1e96d75142be2194575f930737d1ebf96dbc6cf38`
- `submission-source.zip`: `491146bd26c5a1445cdbd6fef1dc3f28a698e5f5bbf18f3dbd4c1deed86cd8d5`
- writing `CHECKSUMS.sha256`: `9159991bc1ad2a400fd7edcb11509b732224b500ee800a5c66a55705b4092a2e`
- `validation-source.zip`: `e20ddbd7500c238c461fd2e1b7c61fcb58bbc96e39db038aa8cf17ccf42752e1`
- `TEST_RESULTS.txt`: `7f0626d67cd59b1905b05ff6a5256a6a75e869326643320c792f3690166ebca0`
- `BLL_COEFFICIENT_AUDIT.txt`: `6b1ff6faeeda1829940aaa7b3e590ef7e7ba68d7af0c4c2701b2ba48601020db`
- validation `CHECKSUMS.sha256`: `50e24d1b4e2aff976d6ab6aa6e551c8d8b7e3d8b969d97d6e95ab1adabdd701f`

## Disposition of a prior false-positive review

One complete editorial read of the invalidated predecessor alleged that the
clean-boundary coefficient lost a factor `2^(k-1)` between equations (9) and
(10).  The objection compared an `E^(k-1)` coefficient with an `N^(k-1)`
coefficient.  The proof explicitly has `N=2E`, so

`2^k m_k E^(k-1) / N^(k-1) = 2 m_k`.

For `k=3`, this changes the normalized clean term from the alleged `8/9` to the
printed `2/9`.  The finding was therefore not supportable and was not counted
as a gate pass; a fresh full editorial gate was commissioned on the active
artifact.

## Prior pre-commit same-source terminal gates

The three roles independently received only the pre-commit 29-page PDF with
SHA-256
`27e60040442ee19436603f5534d0acffabb50f79716c818fe241f1c9e8aa0d84` and
their complete-paper contract, and were required to verify the hash and page
count.  These verdicts remain useful same-source evidence, but they are not
terminal votes for the current rebuilt PDF hash.

- hostile mathematical gate: **strong accept**, **no revision**, confidence
  `0.97`, complete-paper coverage, gate passed; no findings.  Bounded spot
  checks independently confirmed the collision formulas, defect-two extrema,
  `A_{m,q}` ledger, square profiles, and odd limiting maximum.
- Combinatorica editorial/production gate: **strong accept**, **no revision**,
  confidence `0.94`, complete-paper coverage, gate passed.  It judged Sections
  7--8 to earn their roughly 17 pages and found further compression likely to
  weaken auditability rather than improve focus.
- structural-strengthening/tightness/priority gate: **strong accept**, **no
  revision**, confidence `0.92`, complete-paper coverage, gate passed; no findings.

The expansion gate closed each potentially material frontier:

- a universal constant below `14/3` does not follow because the independent
  boundary union bound approaches that value;
- sharpening the `7/6`--`5/3` square-profile bracket requires a new structural
  relation between a permutation and its inverse;
- the paper already states the available growing-pattern regimes, including
  relative balance under `k! k^3=o(N)`;
- fixed-aspect all-size completion for `k>=5` would require new control of the
  odd-padding interior-rank vector;
- six terminology-diverse searches plus primary-source checks found no
  competing all-size log-free profile-discrepancy or exact signed-grid result;
- the fixed-aspect and four-point claims are correctly qualified and do not
  overstate global optimality.

## Current-hash full-gate refresh

After the source package was committed, the deterministic PDF build acquired a
new provenance epoch while the manuscript TeX blobs remained unchanged.  The
resulting current 29-page PDF has SHA-256
`b8a4bf5c3b0c5bb28dd4b4f1e96d75142be2194575f930737d1ebf96dbc6cf38`.
The older votes above were therefore quarantined by byte identity and the full
paper gates were rerun on this exact hash:

- hostile technical gate: **strong accept**, **no revision**, high confidence;
  the reviewer read the complete PDF and found the construction, cancellation,
  boundary completion, exact-profile formulas, aspect analysis, and all-size
  four-point extension internally coherent;
- Combinatorica editorial/production gate: **accept**, no required revision,
  confidence `0.88`; the only suggestions were optional author communication
  about the published BLL coefficient and an optional algorithmic synopsis;
- structural/tightness expansion gate: **accept**, no required revision,
  confidence `0.90`; further sharp constants, converse bounds, and larger fixed
  patterns were classified as future research rather than missing claims.

No manuscript edit followed these current-hash reviews.

## Remaining uncertainty and external authority

The searches found no direct competing all-size log-free permutation-profile
construction or exact signed-rectangle/aspect result, but finite literature
search cannot certify universal priority.  The BLL coefficient comparison is
independently checked but has not been externally confirmed by those authors.
Combinatorica significance and acceptance remain editorial judgments.  All
four authors must approve this exact revised PDF and final cover letter before
submission.  No upload, submission, public release, license acceptance, or
third-party communication was performed or authorized by this work.

## Bounded conclusion

For the exact 29-page PDF with SHA-256
`b8a4bf5c3b0c5bb28dd4b4f1e96d75142be2194575f930737d1ebf96dbc6cf38`, the
completed current-hash gates found no supportable major or minor manuscript
revision.  The author-side manuscript and reproducibility package are ready to
proceed to exact-candidate author confirmation and portal preparation.  This is
a bounded conclusion about the inspected artifact and evidence, not a guarantee
of priority, editorial selection, peer-review outcome, or journal acceptance.

## Superseding final refresh after the 2026-09-03 hostile paper-only review

A new direct hostile read raised two auditability points rather than a proof
error.  Both were repaired before the final freeze:

- the Data availability declaration now distinguishes auxiliary finite checks
  from proof dependence; and
- the finite four-pattern ledger writes repeated binomial factors as
  `c_3c_3`, `c_4c_4`, and `c_2c_2`, eliminating the possible visual or
  text-extraction ambiguity between a subscript and an exponent.

The second repair followed an editorial report on predecessor PDF
`7213392e03bc59fa796bd3db5fe6746eb304e0d087088e4fa68f8189c07ad078` that
misread the correctly typeset factors `c_3^2`, `c_4^2`, and `c_2^2` as reversed
powers.  The underlying identities and six-class expansion were already
correct; the notation was changed because the ambiguity was cheap to remove.
Every review of that predecessor hash is quarantined.

The superseding candidate is the 29-page PDF with SHA-256
`eb5468339c6a1f4392d3903a92018cc63e6b70f4aacbd24532e37b6776acd1b1`.
Its manuscript source blob is
`9e8ed9b09e626a4145a2d2ef3e90991e986b4d45`.  Fresh source packaging produced
`submission-source.zip` SHA-256
`c1d933638df146d1a9456b45b7e41b48bfdcc554fe3da9ee3487991000e683ac`;
a second unchanged run reproduced every writing and validation release byte for
byte.  The active validation package passed all 28 tests, and the dedicated
published-coefficient audit again returned `BLL_COEFFICIENT_AUDIT_OK`.

Three fresh complete-paper roles inspected only the superseding PDF:

- hostile technical: **strong accept**, **no revision**, confidence `0.84`;
  no major or minor finding;
- Combinatorica editorial/auditability: **strong accept**, **no revision**,
  confidence `0.91`; no major or minor finding, with the repeated-factor ledger
  explicitly judged visually unambiguous;
- structural-strengthening/tightness expansion: **pass**, no material change
  required, confidence `0.84`; the remaining low-order exact optima and sharper
  all-size constants for larger fixed patterns were classified as future work,
  not missing support for a current claim.

No manuscript edit followed these three reviews.  Thus the bounded final
conclusion is that the completed gates found no supportable major or minor
revision in exact artifact
`eb5468339c6a1f4392d3903a92018cc63e6b70f4aacbd24532e37b6776acd1b1`.
Priority and editorial acceptance remain external judgments, and all four
authors must approve this exact PDF before submission.

## Current 30-page freeze (2026-09-04)

The active Combinatorica candidate is the 30-page PDF with SHA-256
`68e7c9c977b736f96a2f924d54d1fb61f1b7437382f2c6bc2becf7f9aa4df42c`.
Every earlier hash in this file is quarantined. Three fresh complete-paper
roles inspected only this PDF (not a delta):

- hostile technical: **strong accept**, **no revision**, confidence `0.81`;
  no required findings;
- Combinatorica editorial/auditability: **strong accept**, **no revision**,
  confidence `0.87`; no required findings;
- structural-strengthening/tightness expansion: **strong accept**, **no
  revision**, confidence `0.86`; remaining sharper constants and optional
  generalizations were classified as future work.

Live validation on this freeze: 35 tests `OK`; `./validation/package.sh`
returned `VALIDATION_PACKAGE_OK tests=35`. Paper binding
`validation/PAPER_ARTIFACT.sha256` matches the frozen PDF and
`writing/combinatorica/release/manuscript.pdf`.

No manuscript edit followed these three reviews. The bounded conclusion is
that the completed gates found no supportable major or minor revision in
exact artifact
`68e7c9c977b736f96a2f924d54d1fb61f1b7437382f2c6bc2becf7f9aa4df42c`.
Priority and editorial acceptance remain external judgments. No upload or
submission was performed.
