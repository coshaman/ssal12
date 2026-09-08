Submission source for "Near-Balanced Permutations at Every Size".

Build command:
  TZ=UTC SOURCE_DATE_EPOCH=1788307200 FORCE_SOURCE_DATE=1 \
    latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

The fixed environment above reproduces the released PDF byte-for-byte with the
tested TeX toolchain.  Omitting it still builds the same manuscript content but
allows volatile PDF metadata.

Files:
- main.tex: manuscript and bibliography;
- sharp_four.tex: bounded-insertion arguments, including the explicit all-size
  four-profile construction and the separate prescribed-aspect fixed-k realization theorem.

The manuscript uses standard LaTeX packages, contains one inline LaTeX schematic,
and needs no external figure or data files to compile. The separate supplement
validation-source.zip contains exact rational and Q(sqrt(3)) primal/dual
certificates with a solver-free, standard-library Python checker. After extraction:
  python3 -B -m validation.certificate_audit
  python3 -B -m validation.manuscript_audit
These check finite certificates and selected displayed-source data, not the
universal proofs or an execution of the nonconstructive family. The supplement
is not a LaTeX input and should accompany the PDF when submitted to the journal.
