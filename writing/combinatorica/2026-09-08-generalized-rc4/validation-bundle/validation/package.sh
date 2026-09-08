#!/usr/bin/env bash
set -euo pipefail
VALIDATION_ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPO_ROOT=$(CDPATH= cd -- "$VALIDATION_ROOT/.." && pwd)
TMP_BASE=${SSAL12_TMP_ROOT:-${TMPDIR:-${HOME:?}/tmp/tasks}/ssal-aspect-validation}
mkdir -p "$TMP_BASE"
TMP_ROOT=$(mktemp -d "$TMP_BASE/package.XXXXXX")
RELEASE="$VALIDATION_ROOT/release"
FILES=(
  __init__.py
  bll_coefficient_audit.py
  certificate_audit.py
  construction.py
  exact_lp_certificates.json
  independent.py
  lp_certificates.py
  manuscript_agreement.py
  manuscript_audit.py
  oracle.py
  profiles.py
  quadratic.py
  sharp_four.py
  test_lp_certificates.py
  test_manuscript_agreement.py
  test_validation.py
  run.sh
  package.sh
  README.md
  SOURCE_README.txt
  PAPER_ARTIFACT.sha256
)

rm -rf "$RELEASE"
mkdir -p "$TMP_ROOT/source/validation" "$TMP_ROOT/source/paper" \
  "$TMP_ROOT/live-paper" "$TMP_ROOT/fresh" "$RELEASE"

python3 - "$REPO_ROOT" "$VALIDATION_ROOT/PAPER_ARTIFACT.sha256" <<'PY'
from hashlib import sha256
from pathlib import Path
import sys
from zipfile import ZipFile

root = Path(sys.argv[1])
output = Path(sys.argv[2])
paths = (
    "writing/combinatorica/main.pdf",
    "writing/combinatorica/main.tex",
    "writing/combinatorica/sharp_four.tex",
    "writing/combinatorica/release/manuscript.pdf",
    "writing/combinatorica/release/submission-source.zip",
)
for name in paths:
    if not (root / name).is_file():
        raise SystemExit(f"missing paper artifact required for binding: {name}")
if (root / paths[0]).read_bytes() != (root / paths[3]).read_bytes():
    raise SystemExit("paper main.pdf and release/manuscript.pdf are not synchronized")
source_members = {
    "main.tex": root / "writing/combinatorica/main.tex",
    "sharp_four.tex": root / "writing/combinatorica/sharp_four.tex",
    "SOURCE_README.txt": root / "writing/combinatorica/SOURCE_README.txt",
}
with ZipFile(root / paths[4]) as archive:
    if set(archive.namelist()) != set(source_members):
        raise SystemExit("submission-source.zip has an unexpected member set")
    for name, path in source_members.items():
        if archive.read(name) != path.read_bytes():
            raise SystemExit(f"submission source is stale for {name}")
lines = [f"{sha256((root / name).read_bytes()).hexdigest()}  {name}" for name in paths]
output.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
PY

cp -p "$REPO_ROOT/writing/combinatorica/main.tex" "$TMP_ROOT/live-paper/main.tex"
cp -p "$REPO_ROOT/writing/combinatorica/sharp_four.tex" "$TMP_ROOT/live-paper/sharp_four.tex"
cp -p "$TMP_ROOT/live-paper/main.tex" "$TMP_ROOT/source/paper/main.tex"
cp -p "$TMP_ROOT/live-paper/sharp_four.tex" "$TMP_ROOT/source/paper/sharp_four.tex"

if ! (
  cd "$REPO_ROOT"
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest \
    validation.test_validation validation.test_lp_certificates validation.test_manuscript_agreement -v
) >"$TMP_ROOT/live-tests.txt" 2>&1; then
  cat "$TMP_ROOT/live-tests.txt" >&2
  exit 1
fi
if ! (
  cd "$REPO_ROOT"
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.manuscript_audit \
    --main-source "$TMP_ROOT/live-paper/main.tex" \
    --sharp-four-source "$TMP_ROOT/live-paper/sharp_four.tex"
) >"$TMP_ROOT/live-manuscript-audit.txt" 2>&1; then
  cat "$TMP_ROOT/live-manuscript-audit.txt" >&2
  exit 1
fi
if ! (
  cd "$REPO_ROOT"
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.certificate_audit
) >"$TMP_ROOT/live-certificate-audit.txt" 2>&1; then
  cat "$TMP_ROOT/live-certificate-audit.txt" >&2
  exit 1
fi
if ! (
  cd "$REPO_ROOT"
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.bll_coefficient_audit
) >"$TMP_ROOT/live-bll-audit.txt" 2>&1; then
  cat "$TMP_ROOT/live-bll-audit.txt" >&2
  exit 1
fi

for file in "${FILES[@]}"; do
  cp -p "$VALIDATION_ROOT/$file" "$TMP_ROOT/source/validation/$file"
done
ZIP_MEMBERS=("${FILES[@]/#/validation/}" paper/main.tex paper/sharp_four.tex)
python3 - "$TMP_ROOT/source" "$RELEASE/validation-source.zip" "${ZIP_MEMBERS[@]}" <<'PY'
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

source = Path(sys.argv[1])
archive = Path(sys.argv[2])
with ZipFile(archive, "w", compression=ZIP_DEFLATED, compresslevel=9) as handle:
    for name in sys.argv[3:]:
        path = source / name
        info = ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = ZIP_DEFLATED
        info.create_system = 3
        mode = 0o100755 if path.stat().st_mode & 0o111 else 0o100644
        info.external_attr = mode << 16
        handle.writestr(info, path.read_bytes())
PY
unzip -q "$RELEASE/validation-source.zip" -d "$TMP_ROOT/fresh"
if ! (
  cd "$TMP_ROOT/fresh"
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest \
    validation.test_validation validation.test_lp_certificates validation.test_manuscript_agreement -v
) >"$TMP_ROOT/fresh-tests.txt" 2>&1; then
  cat "$TMP_ROOT/fresh-tests.txt" >&2
  exit 1
fi
if ! (
  cd "$TMP_ROOT/fresh"
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.manuscript_audit
) >"$TMP_ROOT/fresh-manuscript-audit.txt" 2>&1; then
  cat "$TMP_ROOT/fresh-manuscript-audit.txt" >&2
  exit 1
fi
if ! (
  cd "$TMP_ROOT/fresh"
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.certificate_audit
) >"$TMP_ROOT/fresh-certificate-audit.txt" 2>&1; then
  cat "$TMP_ROOT/fresh-certificate-audit.txt" >&2
  exit 1
fi
if ! (
  cd "$TMP_ROOT/fresh"
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.bll_coefficient_audit
) >"$TMP_ROOT/fresh-bll-audit.txt" 2>&1; then
  cat "$TMP_ROOT/fresh-bll-audit.txt" >&2
  exit 1
fi

python3 - "$TMP_ROOT/live-tests.txt" "$TMP_ROOT/live-normalized.txt" <<'PY'
import re
import sys
from pathlib import Path
source = Path(sys.argv[1]).read_text(encoding="utf-8")
if "FAILED" in source or "ERROR" in source or "Traceback" in source:
    raise SystemExit("validation suite failed")
if re.search(r"skipped|expected failure|unexpected success", source, re.I):
    raise SystemExit("validation suite contains a non-passing disposition")
match = re.search(r"Ran ([0-9]+) tests? in [0-9.]+s", source)
if match is None or int(match.group(1)) < 1 or not re.search(r"\nOK\s*$", source):
    raise SystemExit("validation suite summary is malformed")
normalized = re.sub(r"Ran ([0-9]+) tests? in [0-9.]+s", r"Ran \1 tests", source)
Path(sys.argv[2]).write_text(normalized, encoding="utf-8")
PY
python3 - "$TMP_ROOT/fresh-tests.txt" "$TMP_ROOT/fresh-normalized.txt" <<'PY'
import re
import sys
from pathlib import Path
source = Path(sys.argv[1]).read_text(encoding="utf-8")
if "FAILED" in source or "ERROR" in source or "Traceback" in source:
    raise SystemExit("fresh validation suite failed")
if re.search(r"skipped|expected failure|unexpected success", source, re.I):
    raise SystemExit("fresh validation suite contains a non-passing disposition")
match = re.search(r"Ran ([0-9]+) tests? in [0-9.]+s", source)
if match is None or int(match.group(1)) < 1 or not re.search(r"\nOK\s*$", source):
    raise SystemExit("fresh validation suite summary is malformed")
normalized = re.sub(r"Ran ([0-9]+) tests? in [0-9.]+s", r"Ran \1 tests", source)
Path(sys.argv[2]).write_text(normalized, encoding="utf-8")
PY
cmp "$TMP_ROOT/live-normalized.txt" "$TMP_ROOT/fresh-normalized.txt"
cmp "$TMP_ROOT/live-manuscript-audit.txt" "$TMP_ROOT/fresh-manuscript-audit.txt"
cmp "$TMP_ROOT/live-certificate-audit.txt" "$TMP_ROOT/fresh-certificate-audit.txt"
cmp "$TMP_ROOT/live-bll-audit.txt" "$TMP_ROOT/fresh-bll-audit.txt"
{
  echo 'Validation command:'
  echo 'PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest validation.test_validation validation.test_lp_certificates validation.test_manuscript_agreement -v'
  echo
  cat "$TMP_ROOT/fresh-normalized.txt"
} >"$RELEASE/TEST_RESULTS.txt"
cp "$TMP_ROOT/fresh-manuscript-audit.txt" "$RELEASE/MANUSCRIPT_AGREEMENT_AUDIT.txt"
cp "$TMP_ROOT/fresh-certificate-audit.txt" "$RELEASE/CERTIFICATE_AUDIT.txt"
cp "$TMP_ROOT/fresh-bll-audit.txt" "$RELEASE/BLL_COEFFICIENT_AUDIT.txt"
cp "$VALIDATION_ROOT/PAPER_ARTIFACT.sha256" "$RELEASE/PAPER_ARTIFACT.sha256"
(
  cd "$RELEASE"
  unzip -t validation-source.zip >/dev/null
  sha256sum validation-source.zip TEST_RESULTS.txt CERTIFICATE_AUDIT.txt \
    BLL_COEFFICIENT_AUDIT.txt MANUSCRIPT_AGREEMENT_AUDIT.txt PAPER_ARTIFACT.sha256 >CHECKSUMS.sha256
  sha256sum -c CHECKSUMS.sha256 >/dev/null
)
tests=$(python3 -c 'import re,sys; text=open(sys.argv[1],encoding="utf-8").read(); print(re.search(r"Ran ([0-9]+) tests",text).group(1))' "$RELEASE/TEST_RESULTS.txt")
rm -rf "$TMP_ROOT"
echo "VALIDATION_PACKAGE_OK tests=$tests release=$RELEASE"
