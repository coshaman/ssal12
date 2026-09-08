# Recovered incomplete review

Source: child session 20260908_074216_74ce9c, assistant message 6117262, read from the default state database in read-only mode. This is not a completed gate.

Status: **incomplete because the tool-call limit was reached before the report could be finalized.**

- Created the requested report path early:
  `/home/jihoon/paper_ssal/ssal12/writing/combinatorica/review/2026-09-08-generalized-rc4-technical-structural.md`
  It currently contains only the assessment skeleton and is **not yet a finished report**.
- Frozen paper sources were not modified. Disposable probes/builds/renders are under:
  `/home/jihoon/tmp/tasks/ssal-gen4-technical/`

### Identity and reproduction checked

- `main.tex`: `6fcac3048b8f39989f91efe11cd5a54cbbeae7bc6a588c4524eb393ee51a50ea`
- `sharp_four.tex`: `c99f3c8f4a26f629576e8d21b11e0699a3257f5e8d4709e0206c08e2c32e183d`
- `main.pdf`: `6715683a872da64a9cf59225caba1bc96d88cda45e20c0e0f932f530b65e5a79`
- `SOURCE_README.txt`: `1fc3f8b3d9a6f8ea994d718e1f6e2d55e85842faff206feb13ce2957cf90edef`
- `submission-source.zip`: `79e9bca73f48649ff83fa5ceebaa7059ebefb0f8802a92b5136865cdd49f356c`
- `validation-source.zip`: `6984ddb7e1bc8a245d70dbdaf2993cca3f21f8247466ac701e89e49f2f450762`
- `pdfinfo`: 30 pages, letter size.
- Fixed-environment out-of-tree rebuild reproduced the PDF byte-for-byte.
- All 30 pages were extracted and rendered; no confirmed clipping, blank page, or broken figure was found in the inspected layouts.
- Final rebuild log scan showed zero overfull/underfull boxes, unresolved references, multiply-defined labels, or LaTeX errors.

### Technical checks completed

- Read the complete `main.tex`, `sharp_four.tex`, validation source, and extracted/rendered PDF.
- Reconstructed the dependency chain from the universal construction through mechanical-row balance, core cancellation, boundary handling, odd padding, exact rectangles, the relative `N^{1/4}` comparison, insertion expansion, IFT realization, LP certificates, and the explicit four-point family.
- Independent exact probes passed:
  - rectangular profile formula on five small rectangles;
  - defect-two local formula on four small rectangles;
  - 21,818 mechanical rank-bound cases;
  - construction/embedding checks through `N=128`;
  - 114 universal absolute/density checks through `N=40`, `k≤4`;
  - 29 even-to-odd padding recurrence checks;
  - 245 exact relative embedding-squeeze checks through `N=100`.
- Targeted validation tests: **16 passed**.
- Certificate audit:
  - six exact certificates;
  - 46,944 patterns checked;
  - exact `\mathbb Q` and `\mathbb Q(\sqrt3)` arithmetic;
  - all deliberate primal, dual, float, aspect, normalization, and surd corruptions detected.
- Manuscript-agreement audit passed for the displayed `D`, `C`, 24-pattern ledger, four-pattern contrast, square table, fixed-\(k\) table, and `k=6` aliases.
- The cubic moment certificate, `AD=C/32`, 24/29 padding neutrality, ledger maximum `1/144`, and four-pattern contrast were independently rechecked.

### Important finding

The current RC4 source correctly uses the **rising-factorial upper envelope** in the relative-balance proof. The old RC3 intermediate falling-factorial error is not present.

The current concluding remark only says that the *largest* relative-balancing regime remains undetermined; it does **not** contain the stale RC3 claim that all relative balance beyond the factorial condition is open. Therefore the old RC3 mandatory “stale-scope sentence” finding should not be copied into the RC4 report.

No counterexample was found in the targeted checks. The remaining mathematical boundary is that finite certificate replay does not verify the universal proofs, the nonconstructive IFT family, or optimality over arbitrary permutations.

### Missing before completion

- Populate the report with the two final verdict sections.
- Add exact proof-dependency/page locators, prioritized mandatory/optional findings, and evidence-backed dispositions.
- Complete the structural-strengthening pass within confirmed RC4 scope.
- Perform final report readback and post-write package re-verification.
- The full 59-test suite was intentionally not replayed.
