"""Solver-free exact verification of the prescribed-aspect LP certificates.

The JSON input is a checked-in copy of the parent evidence table.  This module
is deliberately independent of the optional SciPy/SymPy certificate
 generator: every coefficient, residual, dual weight, and assignment marginal
is converted from a restricted rational string to :class:`fractions.Fraction`
before it is used.  No floating-point solver or tolerance is used at runtime.

The finite scope is the six approved ``(k, theta)`` additive LP cases in the
certificate table.  It does not verify the manuscript's IFT argument, the
general realization proof, or execution of the nonconstructive family.
"""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
import json
from math import factorial
from pathlib import Path
import re
from typing import Any, Mapping

from .profiles import _local_statistics, rectangular_normalized_leading_coefficients


class CertificateError(ValueError):
    """Raised when a certificate is malformed or fails an exact check."""


_RATIONAL = re.compile(r"[+-]?\d+(?:/\d+)?\Z")
_SUPPORTED_K = frozenset(range(4, 9))
_APPROVED_CASES: dict[tuple[int, Fraction], Fraction] = {
    (4, Fraction(1)): Fraction(2, 3),
    (5, Fraction(1)): Fraction(5, 4),
    (6, Fraction(1)): Fraction(2),
    (7, Fraction(1)): Fraction(62, 21),
    (8, Fraction(1)): Fraction(109, 28),
    (6, Fraction(6, 7)): Fraction(419, 210),
}
_APPROVED_SQUARE_ALPHA: dict[int, Fraction] = {
    4: Fraction(0),
    5: Fraction(0),
    6: Fraction(-1, 5),
    7: Fraction(13, 42),
    8: Fraction(3, 8),
}


@dataclass(frozen=True)
class CertificateSummary:
    """Exact verification summary for one ``(k, theta)`` case."""

    k: int
    theta: Fraction
    q: Fraction
    normalized_constant: Fraction
    patterns: int
    dual_support: int
    dual_lambda: Fraction
    square_alpha: Fraction | None

    @property
    def case_key(self) -> tuple[int, Fraction]:
        return self.k, self.theta


@dataclass(frozen=True)
class CorruptionResult:
    """Outcome of a deliberate in-memory certificate mutation."""

    name: str
    detected: bool
    message: str


@dataclass(frozen=True)
class CertificateAuditReport:
    """Deterministic source-hashed report for the certificate table."""

    input_sha256: str
    formula_code_sha256: str
    certificates: tuple[CertificateSummary, ...]
    corruption_checks: tuple[CorruptionResult, ...]

    @property
    def total_patterns(self) -> int:
        return sum(item.patterns for item in self.certificates)

    def text(self) -> str:
        lines = [
            "LP_CERTIFICATE_AUDIT_V1",
            f"input_sha256={self.input_sha256}",
            f"formula_code_sha256={self.formula_code_sha256}",
            "scope=Exact finite prescribed-aspect additive LP certificates only.",
            "scope_excluded=IFT proof verification and execution of the nonconstructive general family.",
            f"certificates={len(self.certificates)}",
            f"patterns_checked={self.total_patterns} (=46224+720)",
            "square_alpha_consequence=nonnegative k=4,5,7,8 only; k=6 not claimed optimal over all aspects",
        ]
        for item in self.certificates:
            lines.append(
                "case=({k},{theta}) q={q} normalized={normalized} patterns={patterns} "
                "dual_support={support} dual_lambda={lambda_} square_alpha={alpha}".format(
                    k=item.k,
                    theta=item.theta,
                    q=item.q,
                    normalized=item.normalized_constant,
                    patterns=item.patterns,
                    support=item.dual_support,
                    lambda_=item.dual_lambda,
                    alpha=(item.square_alpha if item.square_alpha is not None else "not_applicable"),
                )
            )
        lines.append("corruption_checks=")
        for result in self.corruption_checks:
            lines.append(
                f"  {result.name}={'DETECTED' if result.detected else 'MISSED'}"
            )
        lines.extend([
            "LP_CERTIFICATE_AUDIT_OK",
        ])
        return "\n".join(lines) + "\n"


def _exact_fraction(value: Any, label: str) -> Fraction:
    """Parse only integer or slash-rational JSON values, never a float."""

    if isinstance(value, bool):
        raise CertificateError(f"{label}: boolean is not an exact rational")
    if isinstance(value, int):
        return Fraction(value)
    if not isinstance(value, str) or _RATIONAL.fullmatch(value) is None:
        raise CertificateError(
            f"{label}: expected an integer or slash rational string, got {value!r}"
        )
    try:
        return Fraction(value)
    except (TypeError, ValueError, ZeroDivisionError) as error:
        raise CertificateError(f"{label}: invalid rational {value!r}") from error


def _exact_integer(value: Any, label: str) -> int:
    result = _exact_fraction(value, label)
    if result.denominator != 1:
        raise CertificateError(f"{label}: expected an integer, got {value!r}")
    return result.numerator


def _case_label(k: int, theta: Fraction) -> str:
    return f"case=({k},{theta})"


def _permutation(text: Any, k: int, label: str) -> tuple[int, ...]:
    if not isinstance(text, str) or re.fullmatch(rf"[1-{k}]{{{k}}}", text) is None:
        raise CertificateError(f"{label}: invalid permutation encoding {text!r}")
    values = tuple(int(value) for value in text)
    if set(values) != set(range(1, k + 1)):
        raise CertificateError(f"{label}: encoding is not a permutation")
    return tuple(value - 1 for value in values)


def _require_mapping(value: Any, label: str) -> Mapping[str, Any]:
    if not isinstance(value, Mapping):
        raise CertificateError(f"{label}: expected a JSON object")
    return value


def _load_payload_object(payload_or_path: Mapping[str, Any] | str | Path) -> Mapping[str, Any]:
    if isinstance(payload_or_path, (str, Path)):
        path = Path(payload_or_path)
        try:
            value = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
            raise CertificateError(f"certificate table could not be read: {path}") from error
    else:
        value = payload_or_path
    return _require_mapping(value, "certificate table")


def verify_certificate(record: Mapping[str, Any]) -> CertificateSummary:
    """Verify one primal/dual certificate keyed by exact ``(k, theta)``."""

    record = _require_mapping(record, "certificate")
    k = _exact_integer(record.get("k"), "certificate.k")
    # Keep this guard before factorials or profile enumeration.  Apart from
    # producing a clear error, it prevents hostile unsupported k values from
    # reaching a factorial-sized computation.
    if k not in _SUPPORTED_K:
        raise CertificateError(f"certificate.k: unsupported k={k}")
    theta = _exact_fraction(record.get("theta"), f"certificate.k={k} theta")
    if theta <= 0:
        raise CertificateError(f"{_case_label(k, theta)}: theta must be positive")
    case = _case_label(k, theta)
    scale = 2 * factorial(k) * factorial(k - 2)
    expected_profile = rectangular_normalized_leading_coefficients(k, theta)
    if len(expected_profile) != factorial(k):
        raise CertificateError(
            f"{case}: formula returned {len(expected_profile)} patterns, expected {factorial(k)}"
        )
    g = {pattern: value * scale for pattern, value in expected_profile.items()}

    q = _exact_fraction(record.get("objective_q"), f"{case} objective_q")
    if q <= 0:
        raise CertificateError(f"{case}: objective q must be positive")
    expected_normalized = f"{q}/(2*{k}!*({k}-2)!)"
    if record.get("normalized_q") != expected_normalized:
        raise CertificateError(
            f"{case}: normalized_q metadata is not {expected_normalized!r}"
        )

    raw_matrix = record.get("primal_D")
    if not isinstance(raw_matrix, list) or len(raw_matrix) != k:
        raise CertificateError(f"{case}: primal_D must have {k} rows")
    matrix: list[tuple[Fraction, ...]] = []
    for row_number, raw_row in enumerate(raw_matrix, 1):
        if not isinstance(raw_row, list) or len(raw_row) != k:
            raise CertificateError(f"{case}: primal_D row {row_number} must have {k} entries")
        matrix.append(tuple(
            _exact_fraction(value, f"{case} primal_D[{row_number}]")
            for value in raw_row
        ))
    if sum((sum(row) for row in matrix), Fraction(0)) != 0:
        raise CertificateError(f"{case}: primal_D is not centered")

    residuals = {
        pattern: value - sum(matrix[i][j] for i, j in enumerate(pattern))
        for pattern, value in g.items()
    }
    outside = {
        pattern: residual
        for pattern, residual in residuals.items()
        if abs(residual) > q
    }
    if outside:
        pattern, residual = next(iter(outside.items()))
        raise CertificateError(
            f"{case}: primal inequality violated at {pattern}: {residual} outside [-{q},{q}]"
        )
    if max((abs(value) for value in residuals.values()), default=Fraction(0)) != q:
        raise CertificateError(f"{case}: primal certificate does not attain q exactly")

    raw_support = record.get("dual_signed_support")
    if not isinstance(raw_support, list) or not raw_support:
        raise CertificateError(f"{case}: dual_signed_support must be a nonempty list")
    support: dict[tuple[int, ...], Fraction] = {}
    for index, raw_entry in enumerate(raw_support, 1):
        entry = _require_mapping(raw_entry, f"{case} dual support {index}")
        pattern = _permutation(entry.get("tau"), k, f"{case} dual support {index}.tau")
        if pattern in support:
            raise CertificateError(f"{case}: duplicate dual support pattern {pattern}")
        if pattern not in g:
            raise CertificateError(f"{case}: dual support pattern is not in the formula")
        support[pattern] = _exact_fraction(
            entry.get("weight"), f"{case} dual support {index}.weight"
        )
    if sum((abs(value) for value in support.values()), Fraction(0)) != 1:
        raise CertificateError(f"{case}: dual l1 norm is not exactly 1")

    marginals = tuple(
        sum((weight for pattern, weight in support.items() if pattern[row] == column), Fraction(0))
        for row in range(k)
        for column in range(k)
    )
    if not marginals or len(set(marginals)) != 1:
        raise CertificateError(f"{case}: dual assignment marginals are not constant")
    dual_lambda = marginals[0]
    if sum((weight * g[pattern] for pattern, weight in support.items()), Fraction(0)) != q:
        raise CertificateError(f"{case}: dual objective does not equal q exactly")

    square_alpha: Fraction | None = None
    if theta == 1:
        mu = Fraction(2 * (k - 2), 3)
        square_alpha = Fraction(1, 2) * sum(
            (
                weight
                * (sum(_local_statistics(pattern)[:2]) - 2 * mu)
                for pattern, weight in support.items()
            ),
            Fraction(0),
        )
        expected_alpha = _APPROVED_SQUARE_ALPHA[k]
        if square_alpha != expected_alpha:
            raise CertificateError(
                f"{case}: square dual alpha={square_alpha} differs from approved exact value {expected_alpha}"
            )
        checks = record.get("checks")
        if not isinstance(checks, Mapping) or checks.get("square_alpha") != str(square_alpha):
            raise CertificateError(
                f"{case}: checks.square_alpha is not {str(square_alpha)!r}"
            )

    reported_count = record.get("permutation_count")
    if reported_count is not None and _exact_integer(reported_count, f"{case} permutation_count") != len(g):
        raise CertificateError(f"{case}: permutation_count disagrees with exact formula")

    return CertificateSummary(
        k=k,
        theta=theta,
        q=q,
        normalized_constant=q / scale,
        patterns=len(g),
        dual_support=len(support),
        dual_lambda=dual_lambda,
        square_alpha=square_alpha,
    )


def verify_payload(
    payload_or_path: Mapping[str, Any] | str | Path,
    *,
    require_approved_values: bool = True,
) -> tuple[CertificateSummary, ...]:
    """Verify all six approved ``(k, theta)`` cases in table order."""

    payload = _load_payload_object(payload_or_path)
    if payload.get("all_certificates_valid") is False:
        raise CertificateError("certificate table is marked invalid")
    raw_certificates = payload.get("certificates")
    if not isinstance(raw_certificates, list):
        raise CertificateError("certificate table.certificates must be a list")
    summaries = tuple(verify_certificate(record) for record in raw_certificates)
    by_case: dict[tuple[int, Fraction], CertificateSummary] = {}
    for summary in summaries:
        if summary.case_key in by_case:
            raise CertificateError(
                f"certificate table: duplicate case=({summary.k},{summary.theta})"
            )
        by_case[summary.case_key] = summary
    expected_cases = tuple(_APPROVED_CASES)
    if set(by_case) != set(expected_cases):
        raise CertificateError(
            f"certificate table: expected cases={expected_cases}, got {tuple(by_case)}"
        )
    if require_approved_values:
        for case_key, expected_q in _APPROVED_CASES.items():
            if by_case[case_key].q != expected_q:
                raise CertificateError(
                    f"case=({case_key[0]},{case_key[1]}): q={by_case[case_key].q} does not match approved exact value {expected_q}"
                )
    return tuple(by_case[case_key] for case_key in expected_cases)


def run_corruption_checks(
    payload_or_path: Mapping[str, Any] | str | Path,
) -> tuple[CorruptionResult, ...]:
    """Require representative primal, dual, aspect, and rational mutations to fail."""

    payload = deepcopy(dict(_load_payload_object(payload_or_path)))
    raw_certificates = payload.get("certificates")
    if not isinstance(raw_certificates, list) or not raw_certificates:
        raise CertificateError("cannot mutate an empty certificate table")
    cases: list[tuple[str, dict[str, Any]]] = []

    primal = deepcopy(raw_certificates[0])
    primal_matrix = primal["primal_D"]
    primal_matrix[0][0] = str(Fraction(primal_matrix[0][0]) + 1)
    primal_matrix[0][1] = str(Fraction(primal_matrix[0][1]) - 1)
    cases.append(("primal_centered_entry", primal))

    dual = deepcopy(raw_certificates[0])
    dual["dual_signed_support"][0]["weight"] = str(
        Fraction(dual["dual_signed_support"][0]["weight"]) + Fraction(1, 997)
    )
    cases.append(("dual_weight", dual))

    float_mutation = deepcopy(raw_certificates[0])
    float_mutation["objective_q"] = float(Fraction(float_mutation["objective_q"]))
    cases.append(("floating_objective", float_mutation))

    aspect_mutation = deepcopy(raw_certificates[0])
    aspect_mutation["theta"] = "2"
    cases.append(("aspect", aspect_mutation))

    normalization_mutation = deepcopy(raw_certificates[0])
    normalization_mutation["normalized_q"] = "1/(2*4!*(4-2)!)"
    cases.append(("normalization", normalization_mutation))

    alpha_mutation = deepcopy(raw_certificates[0])
    alpha_mutation["checks"]["square_alpha"] = "1"
    cases.append(("square_alpha", alpha_mutation))

    results: list[CorruptionResult] = []
    for name, record in cases:
        try:
            verify_certificate(record)
        except CertificateError as error:
            results.append(CorruptionResult(name, True, str(error)))
        else:
            raise CertificateError(f"corruption check {name} was accepted")
    return tuple(results)


def audit_certificate_path(path: str | Path) -> CertificateAuditReport:
    """Verify a JSON file and build its deterministic source-hashed report."""

    source_path = Path(path)
    source_bytes = source_path.read_bytes()
    try:
        payload = json.loads(source_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise CertificateError(f"certificate table is not valid UTF-8 JSON: {source_path}") from error
    summaries = verify_payload(payload)
    mutations = run_corruption_checks(payload)
    formula_path = Path(__file__).with_name("profiles.py")
    return CertificateAuditReport(
        input_sha256=sha256(source_bytes).hexdigest(),
        formula_code_sha256=sha256(formula_path.read_bytes()).hexdigest(),
        certificates=summaries,
        corruption_checks=mutations,
    )


def default_certificate_path(root: str | Path | None = None) -> Path:
    """Return the packaged certificate table, or the module-local copy."""

    if root is None:
        return Path(__file__).with_name("exact_lp_certificates.json")
    root_path = Path(root)
    packaged = root_path / "validation" / "exact_lp_certificates.json"
    return packaged if packaged.is_file() else root_path / "exact_lp_certificates.json"


__all__ = [
    "CertificateAuditReport",
    "CertificateError",
    "CertificateSummary",
    "CorruptionResult",
    "audit_certificate_path",
    "default_certificate_path",
    "run_corruption_checks",
    "verify_certificate",
    "verify_payload",
]
