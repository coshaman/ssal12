# Consolidation provenance — ssal12 canonical successor

Date: 2026-08-31

Canonical source: `/home/jihoon/paper_ssal/ssal12/revision/manuscript.tex`

## Decision

There is one active permutation-profile paper. The active scientific successor
is ssal12. `ssal10-high` and `ssal13-temp1` are retained as provenance and
independent verification sources, not as concurrent submissions.

This is scientific consolidation, not concatenation: overlapping headline
claims and duplicate proof routes were excluded, while only material that
changes the canonical theorem package or supplies a genuinely different
mechanism was absorbed.

## Material absorbed from ssal10-high

| Source contribution | Canonical location | Treatment |
|---|---|---|
| General packet movement / boundary stability | `The boundary decomposition` → `Transport beyond the critical scale` | Preserved as the weighted packet-support interpolation lemma and explicit boundary-strip theorem, including the transport and two-packet interaction terms. It now follows the completed canonical boundary proof; the sharper ssal12 critical kernel remains primary for first-order asymptotics. |
| Pattern-resolved factorial estimate | `The high-pattern-length transition and two obstructions` | Reconciled with the ssal12 factorial ledger and mechanical selector. The exact identity `W(R)=(b-gcd(b,r))/2` transfers the explicit bound `43 k^4 N^(k-1) exp(4k^2/sqrt(N))/(k!)^2`. |
| Complementary controller envelope | `complementary all-order estimate` proposition | Preserved as the finite bound `7 k^3 (N+2sqrt(N))^(k-1)/(6k!)`; it sharpens the fixed-`k` leading coefficient without replacing the main jitter proof or factorial-resolved estimate. |
| Large-pattern weak-sequence encoding | `normalized additive range` corollary | Preserved, including the threshold `3/sqrt(2)` below the top order. |
| Square-subsequence obstruction | `square-subsequence obstruction` proposition | Preserved with its exact increasing-pattern sum and limit `exp(-c^3/6)`. |
| Universal integrality obstruction | End of the same section | Preserved as context at scale `(e+o(1)) sqrt(N)`. |
| Headline every-order optimality theorem | Existing ssal12 main theorem | Not duplicated. |
| Alternative midpoint selector construction | Historical ssal10 source | Not made canonical because it would invalidate ssal12's exact mechanical-row and fixed-offset formulas. |

## Material absorbed from ssal13-temp1

| Source contribution | Canonical location | Treatment |
|---|---|---|
| Alternating one-sheet rectangular construction | Appendix `An independent alternating one-sheet family` | Preserved as a comparison proposition with its distinct defect-one parity cancellation, outside the main theorem spine. |
| Two-sheet fixed-rank chamber and exact `k=4` material | Existing ssal12 exact-rectangle sections | Not duplicated; ssal12 already has the stronger exact rectangular and aspect-ratio analysis. |
| Every-order vector-rounding route | Historical ssal13 source | Excluded from the active path; it is a second, less direct completion mechanism. |
| Relative-balance statement | Existing ssal12 ledger and high-k section | Not duplicated. |

## Verification

`revision/artifact/consolidation_verify.py` independently checks:

1. the exact controller-envelope inequalities behind the complementary `7/6` bound;
2. the exact mechanical-selector earthmover identity through `b=500`;
3. the packet-support interpolation bound and adjacent-swap packet bound;
4. finite selector-transport envelopes;
5. the exact defect-one formula for alternating one-sheet rectangles;
6. the exact increasing-pattern formula used by the square obstruction.

`revision/reproduce.py` executes this checker inside its read-only source
snapshot and records `consolidation-audit.json` in the output manifest.

## Submission rule

Only the ssal12 consolidated source may be prepared for submission. Do not
submit or circulate the ssal10-high or ssal13-temp1 manuscripts as separate
papers. Their repositories remain available to audit provenance and compare
independent proof/checking routes.
