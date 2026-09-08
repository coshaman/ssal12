# Clean Combinatorica writing directory

This directory is the sole clean writing path for the focused permutation-profile paper.
All superseded manuscripts and validation artifacts are frozen under
`../../archive/2026-09-02-pre-clean-submission/`; they are not imported wholesale
and are not submission sources.

## Target and template

Target: **Combinatorica**.

The journal's official Instructions to Authors dated 2024-06-27 provide no custom LaTeX class. They require a vanilla manuscript of at most 30 pages in 11-point LaTeX on US letter paper with one-inch margins. `main.tex` starts from that official format contract rather than from an inherited project template.

Official sources checked 2026-09-03:

- https://link.springer.com/journal/493/submission-guidelines
- https://media.springer.com/full/springer-instructions-for-authors-assets/pdf/95445_1085900_493_CCA_Instructions_to_authors_20240627.pdf
- https://combinatorica.hu/#submit

## Canonical files

- `main.tex` — complete manuscript and inline bibliography.
- `sharp_four.tex` — bounded-insertion arguments included by `main.tex`: the explicit all-size four-pattern construction and the separate general fixed-k realization theorem.
- `build.sh` — clean deterministic local build.
- `package.sh` — creates and independently recompiles the submission-source archive.
- `REVIEW_RESOLUTION.md` — disposition of the manuscript-only referee objections.
- `VENUE_REQUIREMENTS.md` — live venue contract used for this package.
- `AUTHOR_CONFIRMATION_REQUIRED.md` — facts/actions that cannot be autonomously attested.

Disposable build trees are created under `/home/jihoon/tmp/tasks/` and removed
after successful verification.  The only generated files retained here are the
current `main.pdf` and the current submission deliverables in `release/`; neither
is a writing source.

## Build

```bash
./build.sh
```

The resulting PDF is `main.pdf`. The current candidate has 30 pages. A successful build must have 30 or fewer pages and no unresolved references or citations.

## Freeze a submission package

```bash
./package.sh
```

This creates `release/manuscript.pdf`, `release/submission-source.zip`, and `release/CHECKSUMS.sha256`, then recompiles the ZIP after fresh extraction in a disposable directory under `/home/jihoon/tmp/tasks/`.

No upload, submission, license acceptance, or public release is authorized by these scripts.
