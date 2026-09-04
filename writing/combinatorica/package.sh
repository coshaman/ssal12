#!/usr/bin/env bash
set -euo pipefail
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
export TZ=UTC
SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-1788307200}
export SOURCE_DATE_EPOCH FORCE_SOURCE_DATE=1
TMP_BASE=${SSAL12_TMP_ROOT:-${TMPDIR:-${HOME:?}/tmp/tasks}}
mkdir -p "$TMP_BASE"
VERIFY_ROOT=$(mktemp -d "$TMP_BASE/ssal12-writing-package.XXXXXX")
RELEASE="$ROOT/release"
"$ROOT/build.sh"
rm -rf "$RELEASE"
mkdir -p "$RELEASE" "$VERIFY_ROOT/source"
cp -p "$ROOT/main.tex" "$ROOT/sharp_four.tex" "$ROOT/SOURCE_README.txt" "$VERIFY_ROOT/source/"
python3 - "$VERIFY_ROOT/source" "$RELEASE/submission-source.zip" <<'PY'
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

source = Path(sys.argv[1])
archive = Path(sys.argv[2])
with ZipFile(archive, "w", compression=ZIP_DEFLATED, compresslevel=9) as handle:
    for name in ("main.tex", "sharp_four.tex", "SOURCE_README.txt"):
        info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = ZIP_DEFLATED
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        handle.writestr(info, (source / name).read_bytes())
PY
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
