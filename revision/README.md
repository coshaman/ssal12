# Saturation revision owner

This directory is the sole writable successor for the scientific-saturation revision begun on 2026-08-30 KST. Read this file first, then `frontier.md`, `proof_notes.md`, `literature.md`, `venue.md`, and `manuscript.tex`. The predecessor package remains evidence, not authority.

The successor strengthens the square-subsequence result to an explicit permutation of **every** order: an even order uses a near-square complete signed grid plus a prefix-balanced partial row, and an odd order appends one northeast point. The paper gives the simultaneous bound `2*3^(k-1)k^4 N^(k-1)/k!`, improves it to `4e^2k^4 N^(k-1)/k!` once `N>=2k^2+1`, proves relative balance whenever `k!k^4=o(N)`, and gives an exact bivariate binomial-basis formula for every profile entry of every complete rectangle, including leading discrepancy constants for the square specialization. The artifact checks these claims independently on finite instances.

## Pre-write repository discovery

- Git root: `/home/jihoon/paper_ssal/ssal12`.
- Branch: `codex/near-balanced-profiles`; HEAD before this owner existed: `9e2527b1336b34498854e2ad5d70fe8e8624de0c` (`Add packaged audit archive`).
- Remote: `origin = https://github.com/coshaman/ssal12`; the branch tracked `origin/codex/near-balanced-profiles` at the same commit.
- Worktrees: only `/home/jihoon/paper_ssal/ssal12` at that HEAD. Sparse checkout: disabled. Submodules: none.
- Pre-existing dirt: none (`git status --porcelain=v2 --branch --untracked-files=all` reported only branch headers).
- Repository guidance/build rules: the only tracked guidance was `near_balanced_profiles/README.md`, which specifies `python -m unittest near_balanced_profiles.test_verify -v` and `python -m near_balanced_profiles.audit`; the historical plan also calls for LaTeX compilation and PDF inspection. There was no Makefile, latexmk configuration, dependency lock, CI configuration, CODEOWNERS, license, or top-level contribution guidance.
- Existing claim/evidence owners: `near_balanced_profiles/proof_audit.md` (proof), `near_balanced_profiles/priority_audit.md` (literature priority), `near_balanced_profiles/results.json` plus `audit.py`/`test_verify.py` (computation), and `near_balanced_profiles/manuscript.tex` (claims). They are retained as frozen predecessor evidence because all are members of the dated packaged archive.
- Frozen predecessor paths: every path tracked at the pre-write HEAD, including `near_balanced_profiles/**`, `docs/superpowers/plans/2026-08-30-near-balanced-profiles.md`, and `near_balanced_profiles_audit_2026-08-30.zip`. The archive SHA-256 is `de5687534ac89c8ff8f5a2b8e722a7ade159185e8ecbf8d198d17ae49df3fd2e`. The committed predecessor PDF SHA-256 is `6953e291ced0bd5b9a3c8313d34840131fae16682cdc0202a8682deb1dbf20f5`. No frozen path may be changed; exact Git blob identities remain available at commit `9e2527b1336b34498854e2ad5d70fe8e8624de0c`.
- Package consistency warning: every archived member matched its worktree counterpart byte-for-byte except `near_balanced_profiles/results.json`; the archived member was 3030 bytes with SHA-256 `b9de7baa436bd45160c71d0964b002325a1e1e6a3494c6cfd95d60d011f08554`, while the committed file was 2890 bytes with SHA-256 `a24c6232686856c33bebb754b33866ea377df0532e21eea2074b1d83ba378094`. A fresh diff showed that the JSON data are identical and the difference is CRLF versus LF line endings. This is a byte-normalization limitation, not a scientific mismatch and not permission to alter the package.
- Generated predecessor paths: `near_balanced_profiles/manuscript.pdf` and `near_balanced_profiles/results.json`; `audit.py` writes the latter in-tree. Historical LaTeX logs, `__pycache__`, and rendered page PNGs were removed in commit `903cc730ad3399cc98b53fc75ff5232d5e8e23f6`.
- Unique active writable manuscript: `revision/manuscript.tex`, a successor copied from the frozen predecessor before scientific edits. Until a separate bibliography is introduced, its inline `thebibliography` is the unique active bibliography.
- Current package/venue/deadline assumptions: the repository documents only the dated near-balanced-profile audit package. It names no submission venue, deadline, format, anonymity mode, page limit, or artifact track. Venue selection is therefore evidence-driven and owned by `revision/venue.md`; no deadline will be inferred.
- Author-controlled gates: author names/order, affiliations, corresponding author, acknowledgments/funding, conflicts, prior/concurrent-submission disclosures, AI/tool disclosure, ORCIDs, and approval to submit are undocumented. They do not block local scientific revision but remain external submission gates.

## Owner boundaries

- `frontier.md`: the one deduplicated stable-ID claim/risk/opportunity frontier and disposition ledger.
- `proof_notes.md`: definitions, derivations, proof obligations, counterexamples, validation scope, and failed routes.
- `literature.md`: dated primary-source novelty and citation audit, with bounded negative-search statements.
- `venue.md`: current official venue requirements, fit comparison, and author-controlled gates.
- `manuscript.tex`: the sole active paper source and inline bibliography unless this file explicitly delegates bibliography ownership.
- `artifact/`: exact construction, an import-independent scaled-geometric construction oracle, direct full-profile enumeration, a separate closed-form clean-boundary oracle, the exact composition/colour-word rectangular-profile formula, local square leading and boundary-oscillation evaluators, the proof-owned simultaneous-bound coefficient ledger, and regression tests. The tests independently enumerate multirow/repeated-column exterior boundaries and verify the stability theorem's clean layer, Bell collision estimates, and finite master bound. The direct enumerator materializes all $k!$ patterns and all $k$-subsets; it is a bounded proof-debugging oracle. The composition formula avoids subset enumeration but is likewise intended as an exact fixed-small-$k$ certificate rather than a scalable large-$k$ counter.
- `reproduce.py`: one-command out-of-tree tests, exact audit, deterministic LaTeX build, start/end frozen-path integrity checks, PDF-text/font checks, and product manifest. It copies `revision/` to a read-only `_source/` snapshot and runs every scientific/build step there, so concurrent edits cannot change the tested source. Generated build products stay outside the repository under `/home/jihoon/tmp/tasks/ssal12/`.

Do not duplicate these owners elsewhere in the repository.

## Clean reproduction

Requirements used by the validated local environment:

- Python standard library (validated with 3.12.12 and independently with system Python 3.10.12);
- `latexmk` 4.76 with pdfTeX 3.141592653-2.6-1.40.22 (TeX Live 2022);
- Poppler `pdftotext`, `pdfinfo`, and `pdffonts`;
- Git.

From the Git root, choose a new empty output directory outside the repository and run:

```text
python3 -I -B revision/reproduce.py \
  --output-dir /home/jihoon/tmp/tasks/ssal12/reproduction-1
```

The command refuses a nonempty or in-repository output path. It first re-executes a read-only byte copy under isolated Python and requires that executing copy to match both the live and snapshotted `revision/reproduce.py`; this closes startup source-load TOCTOU. A sanitized child environment prevents repository-external Python/TeX path injection. It writes the executed `_driver/` copy, tested read-only `_source/` snapshot, `results.json`, `manuscript.pdf`, clean `manuscript.txt`, test/audit/build logs, PDF metadata/font reports, and `manifest.json`. The audit emits every audited profile bin, including zeros; both validators independently reconstruct the full `S_k` label set, total mass, minimum/maximum, and exact discrepancy from those raw counts. A successful run reports passes for start/end frozen predecessor integrity, source-snapshot content and permission stability, exactly twenty-four unit tests, direct-versus-composition profile checks on square and nonsquare rectangles, exact multirow balanced-boundary checks, exact leading-coefficient checks, warning-free LaTeX, extractable text, and embedded non-Type-3 fonts. `SOURCE_DATE_EPOCH`, locale, and timezone are fixed by the driver so two fresh directories under the same declared toolchain must produce identical hashes for the three declared products. Diagnostic logs are evidence, not declared deterministic products: they may retain elapsed times and absolute output paths.
