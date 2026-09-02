#!/usr/bin/env bash
set -euo pipefail
VALIDATION_ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPO_ROOT=$(CDPATH= cd -- "$VALIDATION_ROOT/.." && pwd)
cd "$REPO_ROOT"
PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest validation.test_validation -v
