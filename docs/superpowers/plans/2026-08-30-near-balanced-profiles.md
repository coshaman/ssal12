# Near-Balanced Permutation Profiles Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Audit the fixed signed-grid theorem, independently verify or falsify its proof, and package the result with reproducible computation and a manuscript when justified.

**Architecture:** Keep the mathematical construction and the independent verifier separate. The verifier will construct both total orders directly, enumerate subsets, classify collision defects, and expose controlled mutations. The manuscript and audit report will consume only recorded search results and verifier output.

**Tech Stack:** Python 3 standard library; LaTeX/pdfLaTeX if available; Git.

**Spec:** `C:\Users\owner\.codex\attachments\b174ac71-962c-4e6e-9f2d-6b4217d31a8b\pasted-text-1.txt`

## Global Constraints

- The exact signed-grid total-order definition is authoritative.
- Do not claim sizes beyond `N=2m^2` without a separate proof.
- Stop with `PRIORITY_CONFLICT` or `COLLISION_CANCELLATION_FALSE` if a required gate fails.
- Mutation tests must detect loss of defect-one cancellation.
- Final completion requires fresh verification and a Git commit.

---

### Task 1: Audit package and exact construction

**Files:**
- Create: `near_balanced_profiles/signed_grid.py`
- Create: `near_balanced_profiles/verify.py`
- Create: `near_balanced_profiles/__init__.py`
- Create: `near_balanced_profiles/test_verify.py`

- [ ] Write tests for total-order construction, pattern extraction, defect classification, and the required `m=5,k=5` counts.
- [ ] Run tests to verify they fail because the package is absent.
- [ ] Implement the minimal exact construction and independent enumeration.
- [ ] Run tests and retain the output as evidence.

### Task 2: Mutation and adversarial audit

**Files:**
- Modify: `near_balanced_profiles/verify.py`
- Modify: `near_balanced_profiles/test_verify.py`
- Create: `near_balanced_profiles/audit.py`

- [ ] Add mutations for one colour, one tie-break sign, one-sided perturbation, and incorrect Y tie-breaking.
- [ ] Test that each mutation breaks the intended defect-one uniformity check.
- [ ] Add explicit checks for all fifteen adversarial cases in the brief.
- [ ] Run the complete verifier suite.

### Task 3: Priority report and proof audit

**Files:**
- Create: `near_balanced_profiles/priority_audit.md`
- Create: `near_balanced_profiles/proof_audit.md`
- Create: `near_balanced_profiles/results.json`

- [ ] Record the dated searches and authoritative baseline citations.
- [ ] Formalize the defect-zero, defect-one, bad-count, and discrepancy arguments, or record the exact counterexample.
- [ ] Generate machine-readable results from the verifier.

### Task 4: Manuscript and final packaging

**Files:**
- Create: `near_balanced_profiles/manuscript.tex`
- Create: `near_balanced_profiles/README.md`

- [ ] Write the manuscript only if priority and proof audits pass.
- [ ] Compile and inspect the PDF if applicable.
- [ ] Run the full verification command, inspect status/diff, and commit all artifacts.
