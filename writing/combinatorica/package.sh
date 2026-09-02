#!/usr/bin/env bash
set -euo pipefail
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
if [ -z "${SOURCE_DATE_EPOCH:-}" ]; then
  SOURCE_DATE_EPOCH=$(git -C "$ROOT" log -1 --format=%ct -- main.tex sharp_four.tex 2>/dev/null || true)
  if [ -z "$SOURCE_DATE_EPOCH" ]; then
    SOURCE_DATE_EPOCH=$(python3 - "$ROOT/main.tex" "$ROOT/sharp_four.tex" <<'PY'
import os
import sys
print(int(max(os.path.getmtime(path) for path in sys.argv[1:])))
PY
    )
  fi
fi
export SOURCE_DATE_EPOCH FORCE_SOURCE_DATE=1
TMP_BASE=${SSAL12_TMP_ROOT:-${TMPDIR:-${HOME:?}/tmp/tasks}}
mkdir -p "$TMP_BASE"
VERIFY_ROOT=$(mktemp -d "$TMP_BASE/ssal12-writing-package.XXXXXX")
RELEASE="$ROOT/release"
"$ROOT/build.sh"
rm -rf "$RELEASE"
mkdir -p "$RELEASE" "$VERIFY_ROOT/source"
cp -p "$ROOT/main.tex" "$ROOT/sharp_four.tex" "$ROOT/SOURCE_README.txt" "$VERIFY_ROOT/source/"
(
  cd "$VERIFY_ROOT/source"
  zip -q -X "$RELEASE/submission-source.zip" main.tex sharp_four.tex SOURCE_README.txt
)
mkdir -p "$VERIFY_ROOT/fresh"
unzip -q "$RELEASE/submission-source.zip" -d "$VERIFY_ROOT/fresh"
(
  cd "$VERIFY_ROOT/fresh"
  latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex >/dev/null 2>&1
)
if grep -Eiq 'undefined references|undefined citations|There were undefined' "$VERIFY_ROOT/fresh/main.log"; then
  echo 'fresh archive has unresolved references or citations' >&2
  exit 1
fi
if grep -Eiq 'Overfull \\[hv]box|multiply defined labels' "$VERIFY_ROOT/fresh/main.log"; then
  echo 'fresh archive has a layout overflow or duplicate labels' >&2
  exit 1
fi
pages=$(pdfinfo "$VERIFY_ROOT/fresh/main.pdf" | python3 -c 'import sys; print(next(line.split(":",1)[1].strip() for line in sys.stdin if line.startswith("Pages:")))')
if [ "$pages" -gt 30 ]; then
  echo "fresh archive exceeds 30 pages: $pages" >&2
  exit 1
fi
page_size=$(pdfinfo "$VERIFY_ROOT/fresh/main.pdf" | python3 -c 'import sys; print(next(line.split(":",1)[1].strip().split(" pts",1)[0] for line in sys.stdin if line.startswith("Page size:")))')
if [ "$page_size" != '612 x 792' ]; then
  echo "fresh archive is not US letter: $page_size" >&2
  exit 1
fi
if ! pdffonts "$VERIFY_ROOT/fresh/main.pdf" | python3 -c 'import sys; lines=sys.stdin.read().splitlines()[2:]; bad=[line for line in lines if line.split()[-5] != "yes"]; raise SystemExit(1 if bad else 0)'; then
  echo 'fresh archive contains an unembedded font' >&2
  exit 1
fi
cp "$VERIFY_ROOT/fresh/main.pdf" "$RELEASE/manuscript.pdf"
cp "$ROOT/COVER_LETTER_DRAFT.md" "$ROOT/AUTHOR_CONFIRMATION_REQUIRED.md" "$RELEASE/"
(
  cd "$RELEASE"
  sha256sum manuscript.pdf submission-source.zip COVER_LETTER_DRAFT.md AUTHOR_CONFIRMATION_REQUIRED.md > CHECKSUMS.sha256
)
rm -rf "$VERIFY_ROOT"
echo "PACKAGE_OK pages=$pages release=$RELEASE"
