# Structural follow-up evidence

These are research certificates and counterchecks, not additions to the packaged validation suite and not universal manuscript proof verification. They refer to the active source hashes in the reports. The manuscript and submission ZIPs were not edited.

From this directory:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -B verify_lp_certificates.py
PYTHONDONTWRITEBYTECODE=1 python3 -B boundary_certificate.py
PYTHONDONTWRITEBYTECODE=1 python3 -B four_pattern_pair_certificate.py
PYTHONDONTWRITEBYTECODE=1 python3 -B one_insertion_countercheck.py
```

- `verify_lp_certificates.py`: solver-free exact primal/dual verification against the current repository's square profile formula. Stdlib plus existing validation code. Input `exact_lp_certificates.json`; report `verify_lp_certificates.json`. All 46,224 patterns checked; two deliberately corrupted certificates rejected. `exact_certificates.py` is the original optional candidate generator (requires existing NumPy/SciPy), not the parent verifier.
- `boundary_certificate.py`: stdlib-only exact binomial-polynomial count for the 16-block Thue-Morse row. It proves that specific candidate's asymptotic coefficient, not a general boundary obstruction. Output `boundary_certificate.json` also contains all polynomial coefficients.
- `four_pattern_pair_certificate.py`: uses existing SymPy. Independently reconstructs all 24 H pair entries from order volumes, verifies the simpler all-aspect four-pattern dual, and certifies its positive contraction on the natural grouped H pair direction. It does not prove a finite-N mesoscopic expansion. Input `h_pair_full_certificate.txt`; report `four_pattern_pair_certificate.json`.
- `one_insertion_countercheck.py`: stdlib-only direct enumeration including old-point coordinate collisions. Nonzero contrasts in its output are the expected counterexamples to the worker's exact-cancellation claim, not test failures. Its JSON records all finite profiles.
- `pair_kernel_formulas.txt`: the worker's exact continuum orientation formulas, preserved as derivation evidence; the independent H check does not require this file.

Some checks intentionally rewrite their own deterministic reports. Current source-code/PDF hashes are embedded where appropriate. No package installation is part of this workflow.

Assessment owner: `../2026-09-08-structural-assessment.md`. Review reports may be tied to earlier candidate-note hashes; do not promote them to reviews of later edits.
