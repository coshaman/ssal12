#!/usr/bin/env bash
set -euo pipefail
VALIDATION_ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPO_ROOT=$(CDPATH= cd -- "$VALIDATION_ROOT/.." && pwd)
TMP_BASE=${SSAL12_TMP_ROOT:-${TMPDIR:-${HOME:?}/tmp/tasks}}
mkdir -p "$TMP_BASE"
TMP_ROOT=$(mktemp -d "$TMP_BASE/ssal12-validation-package.XXXXXX")
RELEASE="$VALIDATION_ROOT/release"
FILES=(
  __init__.py
  bll_coefficient_audit.py
  construction.py
  independent.py
  oracle.py
  profiles.py
  test_validation.py
  run.sh
  package.sh
  README.md
  SOURCE_README.txt
)

rm -rf "$RELEASE"
mkdir -p "$TMP_ROOT/source/validation" "$TMP_ROOT/fresh" "$RELEASE"

(
  cd "$REPO_ROOT"
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest validation.test_validation -v
) >"$TMP_ROOT/live-tests.txt" 2>&1
(
  cd "$REPO_ROOT"
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.bll_coefficient_audit
) >"$TMP_ROOT/live-bll-audit.txt" 2>&1

for file in "${FILES[@]}"; do
  cp -p "$VALIDATION_ROOT/$file" "$TMP_ROOT/source/validation/$file"
done
(
  cd "$TMP_ROOT/source"
  zip -q -X "$RELEASE/validation-source.zip" "${FILES[@]/#/validation/}"
)
unzip -q "$RELEASE/validation-source.zip" -d "$TMP_ROOT/fresh"
(
  cd "$TMP_ROOT/fresh"
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest validation.test_validation -v
) >"$TMP_ROOT/fresh-tests.txt" 2>&1
(
  cd "$TMP_ROOT/fresh"
  PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.bll_coefficient_audit
) >"$TMP_ROOT/fresh-bll-audit.txt" 2>&1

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
cmp "$TMP_ROOT/live-bll-audit.txt" "$TMP_ROOT/fresh-bll-audit.txt"
{
  echo 'Validation command:'
  echo 'PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest validation.test_validation -v'
  echo
  cat "$TMP_ROOT/fresh-normalized.txt"
} >"$RELEASE/TEST_RESULTS.txt"
cp "$TMP_ROOT/fresh-bll-audit.txt" "$RELEASE/BLL_COEFFICIENT_AUDIT.txt"
(
  cd "$RELEASE"
  unzip -t validation-source.zip >/dev/null
  sha256sum validation-source.zip TEST_RESULTS.txt BLL_COEFFICIENT_AUDIT.txt >CHECKSUMS.sha256
  sha256sum -c CHECKSUMS.sha256 >/dev/null
)
tests=$(python3 -c 'import re,sys; text=open(sys.argv[1],encoding="utf-8").read(); print(re.search(r"Ran ([0-9]+) tests",text).group(1))' "$RELEASE/TEST_RESULTS.txt")
rm -rf "$TMP_ROOT"
echo "VALIDATION_PACKAGE_OK tests=$tests release=$RELEASE"
