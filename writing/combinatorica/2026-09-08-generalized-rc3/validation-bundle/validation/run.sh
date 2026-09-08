#!/usr/bin/env bash
set -euo pipefail
VALIDATION_ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPO_ROOT=$(CDPATH= cd -- "$VALIDATION_ROOT/.." && pwd)
cd "$REPO_ROOT"
PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest \
  validation.test_validation validation.test_lp_certificates validation.test_manuscript_agreement -v
PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.manuscript_audit
PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.certificate_audit
