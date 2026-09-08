# Recovered RC4 structural expansion — incomplete historical evidence

This report was reconstructed by the parent after the original worker exhausted its iteration limit without writing the requested file. It is **not** a completed terminal expansion gate and is not a current-paper acceptance verdict.

## Artifact identity and transfer

- Historical RC4 PDF SHA-256: `d369bd2cbc2d85bfa9712f9ba570fd2c25b8545596d8b1ee46986741870a2851` (30 pages).
- Current PDF SHA-256: `25a3f53638774edd6aa4f1df7362162bb567ade4a7b575f3f6d237606f90e197` (30 pages in the last build).
- Current main.tex SHA-256: `43bb2ca400c07cf09a04288091903eaf8ae27901170ea9c72d7c2f5791706111`.
- Current sharp_four.tex SHA-256: `b26abdd91cc9b1397de5755d6a2321771d36ea92dbb35831bdc88862b02a2892`.
- Parent verified both PDF hashes and compared both TeX sources. The difference is the odd padding reduction 33 to 29 and its neutral-tail proof. General leading-profile, additive-correction and seven-pattern contrast formulas are unchanged. The research leads therefore transfer, but the historical worker's verdict is not a final-artifact review.

## Original evidence and corrections

Original scratch: `/home/jihoon/tmp/tasks/ssal-rc4-structural/`.
Original transcript: `/home/jihoon/.hermes/cache/delegation/live/deleg_9865abaa/task-2.log`.

1. **Fixed-k additive relaxation.** The worker reported q_k = 2/3, 5/4, 2, 62/21, 109/28 for k = 4,...,8, with candidate normalized constants q_k/[2 k! (k-2)!]. Parent inspection found floating-point SciPy LP calls followed by rational reconstruction with `limit_denominator`, not saved exact primal/dual certificates. Several primal scripts impose sum(D) <= 0 rather than equality. The numbers must be independently certified in the intended centered space; feasibility as unit-weight insertions is a separate mathematical question. Resolution owner: `2026-09-08-structural-lp-resolution.md`.

2. **Joint local statistics.** The worker's finite enumeration found changing maximizing (X,Y) classes. This is evidence against extrapolating a single maximizing class from small k, not a universal obstruction. The full-permutation additive LP already includes all these local-statistic combinations; it is not necessary to run a second redundant search over the same additive correction space. A genuinely nonadditive correction is a distinct issue, investigated through insertion interactions below.

3. **Mesoscopic insertion interactions.** The original pair probes demonstrate a potentially nonzero second-order contribution but do not establish a complete construction or improved maximum over all 24 patterns. `pair_contrast.cpp` prints `C/N0^2` while dividing by binom(N0,2), a factor-of-two asymptotic normalization issue. It uses floating-point coordinates and tie-sensitive keys. The m~sqrt(N) power count alone omits single-insertion finite-core errors and first-order neutrality. Resolution owner: `2026-09-08-structural-mesoscopic-resolution.md`.

4. **16-block boundary.** The row consists of eight selected blocks of length b/16, NOT a uniformly bounded-prefix-discrepancy row. Its maximum prefix discrepancy is b/32. The old finite values near 0.01733 do not alone prove an asymptotic obstruction. Parent replaced that inference with exact symbolic composition counts: at a=b=16t, N=512t^2+16t, its discrepancy/N^3 tends to **1277/73728**, greater than 1/144. The contrast tends to **2039/36864**, not 1/18. This rejects this particular boundary-only candidate and no other row family. Exact certificate will be preserved under the current structural evidence directory.

5. **Growing k.** The main theorem's uniform bound 7k^3/N yields absolute density balance for k=o(N^(1/3)); multiplying by k! yields the stated relative criterion k! k^3=o(N). The fixed-k local formula and enumeration do not supply a uniform remainder estimate, so they cannot justify strengthening either regime. A further uniform cancellation estimate, rather than more fixed-k enumeration, would be required. No impossibility claim for wider regimes is established.

## Status

The earlier canonical assertion that the structural pass was complete with no material gain was corrected. The boundary candidate has an exact negative disposition. The fixed-k realization and mesoscopic-interaction leads require the linked current-hash assessments before a structural disposition can be integrated. No active manuscript was edited in this recovery.
