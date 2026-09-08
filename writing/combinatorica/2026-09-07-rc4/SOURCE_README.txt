Submission source for "Near-Balanced Permutations at Every Size".

Build command:
  TZ=UTC SOURCE_DATE_EPOCH=1788307200 FORCE_SOURCE_DATE=1 \
    latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

The fixed environment above reproduces the released PDF byte-for-byte with the
tested TeX toolchain.  Omitting it still builds the same manuscript content but
allows volatile PDF metadata.

Files:
- main.tex: manuscript and bibliography;
- sharp_four.tex: proof of the all-size four-profile limsup theorem.

The manuscript uses standard LaTeX packages, contains one inline LaTeX schematic, and has no external figure or data files.
