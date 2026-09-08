"""Solver-free exact verification of the prescribed-aspect LP certificates.

The JSON input is a checked-in copy of the parent evidence table.  This module
is deliberately independent of the optional SciPy/SymPy certificate
generator: every coefficient, residual, dual weight, and assignment marginal
is converted from exact rational data or a typed ``Q(sqrt(3))`` pair before it
is used.  No floating-point solver, tolerance, expression evaluator, or
optional package is used at runtime.

The finite scope is the five square cases and the algebraic ``(k,theta)=(6,
rho)`` additive LP case in the certificate table.  The latter is also checked
against the three global lower-dual forms and their exact intersections at
``rho`` and ``1/rho``.  This does not verify the manuscript's IFT argument,
the general realization proof, or execution of the nonconstructive family.
"""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
import json
from math import factorial
from pathlib import Path
import re
from typing import Any, Mapping

from .quadratic import Qsqrt3
from .profiles import _local_statistics


class CertificateError(ValueError):
    """Raised when a certificate is malformed or fails an exact check."""


_RATIONAL = re.compile(r"[+-]?\d+(?:/\d+)?\Z")
_SUPPORTED_K = frozenset(range(4, 9))
_RHO = Qsqrt3(Fraction(2), Fraction(-2, 3))
_Q_STAR = Qsqrt3(Fraction(37, 20), Fraction(1, 12))
RHO = _RHO
Q_STAR = _Q_STAR
_APPROVED_CASES: dict[tuple[int, Qsqrt3], Qsqrt3] = {
    (4, Qsqrt3(Fraction(1))): Qsqrt3(Fraction(2, 3)),
    (5, Qsqrt3(Fraction(1))): Qsqrt3(Fraction(5, 4)),
    (6, Qsqrt3(Fraction(1))): Qsqrt3(Fraction(2)),
    (7, Qsqrt3(Fraction(1))): Qsqrt3(Fraction(62, 21)),
    (8, Qsqrt3(Fraction(1))): Qsqrt3(Fraction(109, 28)),
    (6, _RHO): _Q_STAR,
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
    theta: Qsqrt3
    q: Qsqrt3
    normalized_constant: Qsqrt3
    patterns: int
    dual_support: int
    dual_lambda: Qsqrt3
    square_alpha: Fraction | None

    @property
    def case_key(self) -> tuple[int, Qsqrt3]:
        return self.k, self.theta


@dataclass(frozen=True)
class CorruptionResult:
    """Outcome of a deliberate in-memory certificate mutation."""

    name: str
    detected: bool
    message: str


@dataclass(frozen=True)
class GlobalAspectSummary:
    """Exact global lower-dual and intersection checks for ``k=6``."""

    k: int
    rho: Qsqrt3
    q_star: Qsqrt3
    form_names: tuple[str, ...]
    intersections: int


@dataclass(frozen=True)
class CertificateAuditReport:
    """Deterministic source-hashed report for the certificate table."""

    input_sha256: str
    formula_code_sha256: str
    certificates: tuple[CertificateSummary, ...]
    global_aspect: GlobalAspectSummary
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
            "square_alpha_consequence=nonnegative k=4,5,7,8 only; k=6 square alpha is retained but not used for global aspect optimality",
            "global_aspect=exact Q(sqrt(3)) k=6 primal at rho; lower-dual forms W_left,W_right,W_square",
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
        lines.append(
            "global=OK k={k} rho={rho} q_star={q} forms={forms} intersections={intersections}".format(
                k=self.global_aspect.k,
                rho=self.global_aspect.rho,
                q=self.global_aspect.q_star,
                forms=",".join(self.global_aspect.form_names),
                intersections=self.global_aspect.intersections,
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


def _exact_quadratic(value: Any, label: str) -> Qsqrt3:
    """Parse a rational or typed ``{"a": ..., "b": ...}`` pair.

    The pair is intentionally structural JSON data.  Algebraic expressions
    such as ``"2-2*sqrt(3)/3"`` are not accepted or evaluated at runtime.
    """

    if isinstance(value, Mapping):
        if set(value) != {"a", "b"}:
            raise CertificateError(f"{label}: Q(sqrt(3)) value must have exactly a and b")
        return Qsqrt3(
            _exact_fraction(value["a"], f"{label}.a"),
            _exact_fraction(value["b"], f"{label}.b"),
        )
    try:
        return Qsqrt3(_exact_fraction(value, label), Fraction(0))
    except CertificateError:
        raise


def _exact_integer(value: Any, label: str) -> int:
    result = _exact_fraction(value, label)
    if result.denominator != 1:
        raise CertificateError(f"{label}: expected an integer, got {value!r}")
    return result.numerator


def _case_label(k: int, theta: Qsqrt3) -> str:
    return f"case=({k},{theta})"


def _normalized_profile(k: int, theta: Qsqrt3) -> dict[tuple[int, ...], Qsqrt3]:
    """Compute the exact normalized profile in ``Q(sqrt(3))``."""

    mean = Qsqrt3(Fraction(2 * (k - 2), 3))
    one = Qsqrt3.one()
    interaction_factor = Qsqrt3(Fraction(k, k - 1))
    values: dict[tuple[int, ...], Qsqrt3] = {}
    for pattern in permutations(range(k)):
        tx, ty, _, _, interaction = _local_statistics(pattern)
        h = (
            Qsqrt3(Fraction(tx)) - mean
        ) / theta + one - interaction_factor * interaction + theta * (
            Qsqrt3(Fraction(ty)) - mean
        )
        values[pattern] = h / (2 * factorial(k) * factorial(k - 2))
    return values


def _metadata_normalization(
    value: Any,
    q: Qsqrt3,
    k: int,
    label: str,
) -> None:
    """Check legacy rational metadata or a typed algebraic normalization."""

    if isinstance(value, Mapping):
        observed = _exact_quadratic(value, label)
        expected = q / (2 * factorial(k) * factorial(k - 2))
        if observed != expected:
            raise CertificateError(f"{label}: typed value {observed} is not {expected}")
        return
    expected = f"{q}/(2*{k}!*({k}-2)!)"
    if value != expected:
        raise CertificateError(f"{label} metadata is not {expected!r}")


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
    theta = _exact_quadratic(record.get("theta"), f"certificate.k={k} theta")
    if theta <= 0:
        raise CertificateError(f"{_case_label(k, theta)}: theta must be positive")
    case = _case_label(k, theta)
    scale = 2 * factorial(k) * factorial(k - 2)
    expected_profile = _normalized_profile(k, theta)
    if len(expected_profile) != factorial(k):
        raise CertificateError(
            f"{case}: formula returned {len(expected_profile)} patterns, expected {factorial(k)}"
        )
    g = {pattern: value * scale for pattern, value in expected_profile.items()}

    q = _exact_quadratic(record.get("objective_q"), f"{case} objective_q")
    if q <= 0:
        raise CertificateError(f"{case}: objective q must be positive")
    _metadata_normalization(record.get("normalized_q"), q, k, f"{case} normalized_q")

    raw_matrix = record.get("primal_D")
    if not isinstance(raw_matrix, list) or len(raw_matrix) != k:
        raise CertificateError(f"{case}: primal_D must have {k} rows")
    matrix: list[tuple[Qsqrt3, ...]] = []
    for row_number, raw_row in enumerate(raw_matrix, 1):
        if not isinstance(raw_row, list) or len(raw_row) != k:
            raise CertificateError(f"{case}: primal_D row {row_number} must have {k} entries")
        matrix.append(tuple(
            _exact_quadratic(value, f"{case} primal_D[{row_number}]")
            for value in raw_row
        ))
    if sum((sum(row) for row in matrix), Qsqrt3.zero()) != 0:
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
    if max((abs(value) for value in residuals.values()), default=Qsqrt3.zero()) != q:
        raise CertificateError(f"{case}: primal certificate does not attain q exactly")
    raw_summary = record.get("primal_residual_summary")
    if raw_summary is not None:
        summary = _require_mapping(raw_summary, f"{case} primal_residual_summary")
        expected_summary = {
            "active_minus": sum(value == -q for value in residuals.values()),
            "active_plus": sum(value == q for value in residuals.values()),
            "min": min(residuals.values()),
            "max": max(residuals.values()),
            "max_abs": max(abs(value) for value in residuals.values()),
        }
        for key, expected in expected_summary.items():
            if key not in summary:
                raise CertificateError(f"{case}: primal_residual_summary is missing {key}")
            observed = (
                _exact_integer(summary[key], f"{case} primal_residual_summary.{key}")
                if key.startswith("active_")
                else _exact_quadratic(summary[key], f"{case} primal_residual_summary.{key}")
            )
            if observed != expected:
                raise CertificateError(
                    f"{case}: primal_residual_summary.{key}={observed} differs from exact {expected}"
                )

    raw_support = record.get("dual_signed_support")
    if not isinstance(raw_support, list) or not raw_support:
        raise CertificateError(f"{case}: dual_signed_support must be a nonempty list")
    support: dict[tuple[int, ...], Qsqrt3] = {}
    for index, raw_entry in enumerate(raw_support, 1):
        entry = _require_mapping(raw_entry, f"{case} dual support {index}")
        pattern = _permutation(entry.get("tau"), k, f"{case} dual support {index}.tau")
        if pattern in support:
            raise CertificateError(f"{case}: duplicate dual support pattern {pattern}")
        if pattern not in g:
            raise CertificateError(f"{case}: dual support pattern is not in the formula")
        support[pattern] = _exact_quadratic(
            entry.get("weight"), f"{case} dual support {index}.weight"
        )
    if sum((abs(value) for value in support.values()), Qsqrt3.zero()) != 1:
        raise CertificateError(f"{case}: dual l1 norm is not exactly 1")

    marginals = tuple(
        sum((weight for pattern, weight in support.items() if pattern[row] == column), Qsqrt3.zero())
        for row in range(k)
        for column in range(k)
    )
    if not marginals or len(set(marginals)) != 1:
        raise CertificateError(f"{case}: dual assignment marginals are not constant")
    dual_lambda = marginals[0]
    dual_objective = sum(
        (weight * g[pattern] for pattern, weight in support.items()), Qsqrt3.zero()
    )
    if dual_objective != q:
        raise CertificateError(f"{case}: dual objective does not equal q exactly")

    if "dual_l1" in record and _exact_quadratic(record["dual_l1"], f"{case} dual_l1") != 1:
        raise CertificateError(f"{case}: dual_l1 metadata is not exactly 1")
    if "dual_lambda" in record and _exact_quadratic(record["dual_lambda"], f"{case} dual_lambda") != dual_lambda:
        raise CertificateError(f"{case}: dual_lambda metadata disagrees with exact marginals")
    if "dual_objective" in record and _exact_quadratic(record["dual_objective"], f"{case} dual_objective") != q:
        raise CertificateError(f"{case}: dual_objective metadata disagrees with objective_q")
    if "dual_assignment_marginals" in record:
        raw_marginals = record["dual_assignment_marginals"]
        if not isinstance(raw_marginals, list):
            raise CertificateError(f"{case}: dual_assignment_marginals metadata is not a list")
        parsed_marginals = tuple(
            _exact_quadratic(value, f"{case} dual_assignment_marginals")
            for value in raw_marginals
        )
        if parsed_marginals not in {(dual_lambda,), marginals}:
            raise CertificateError(f"{case}: dual_assignment_marginals metadata disagrees with exact marginals")

    square_alpha: Fraction | None = None
    if theta == 1:
        mu = Fraction(2 * (k - 2), 3)
        alpha_value = Qsqrt3(Fraction(1, 2)) * sum(
            (
                weight
                * (sum(_local_statistics(pattern)[:2]) - 2 * mu)
                for pattern, weight in support.items()
            ),
            Qsqrt3.zero(),
        )
        if not alpha_value.is_rational:
            raise CertificateError(f"{case}: square dual alpha is not rational")
        square_alpha = alpha_value.a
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


_GLOBAL_FORM_NAMES = ("W_left", "W_right", "W_square")
_GLOBAL_FORM_COEFFICIENTS: dict[str, tuple[Qsqrt3, Qsqrt3, Qsqrt3]] = {
    "W_left": (Qsqrt3(Fraction(1, 3)), Qsqrt3(Fraction(8, 5)), Qsqrt3.zero()),
    "W_right": (Qsqrt3.zero(), Qsqrt3(Fraction(8, 5)), Qsqrt3(Fraction(1, 3))),
    "W_square": (
        Qsqrt3(Fraction(-1, 5)),
        Qsqrt3(Fraction(12, 5)),
        Qsqrt3(Fraction(-1, 5)),
    ),
}


def _global_h_coefficients(pattern: tuple[int, ...]) -> tuple[Qsqrt3, Qsqrt3, Qsqrt3]:
    tx, ty, _, _, interaction = _local_statistics(pattern)
    mean = Fraction(8, 3)
    return (
        Qsqrt3(Fraction(tx) - mean),
        Qsqrt3.one() - Qsqrt3(Fraction(6, 5)) * interaction,
        Qsqrt3(Fraction(ty) - mean),
    )


def _verify_global_support(
    raw_support: Any,
    name: str,
) -> tuple[tuple[tuple[int, ...], Qsqrt3], ...]:
    if not isinstance(raw_support, list) or not raw_support:
        raise CertificateError(f"global {name}: support must be a nonempty list")
    support: dict[tuple[int, ...], Qsqrt3] = {}
    for index, raw_entry in enumerate(raw_support, 1):
        entry = _require_mapping(raw_entry, f"global {name} support {index}")
        pattern = _permutation(entry.get("tau"), 6, f"global {name} support {index}.tau")
        if pattern in support:
            raise CertificateError(f"global {name}: duplicate support pattern {pattern}")
        weight = _exact_quadratic(entry.get("weight"), f"global {name} support {index}.weight")
        if not weight.is_rational:
            raise CertificateError(f"global {name}: support weights must be rational")
        support[pattern] = weight
    if sum((abs(value) for value in support.values()), Qsqrt3.zero()) != 1:
        raise CertificateError(f"global {name}: dual l1 norm is not exactly 1")
    marginals = tuple(
        sum(
            (weight for pattern, weight in support.items() if pattern[row] == column),
            Qsqrt3.zero(),
        )
        for row in range(6)
        for column in range(6)
    )
    if len(set(marginals)) != 1:
        raise CertificateError(f"global {name}: assignment marginals are not constant")
    return tuple(support.items())


def _support_form(
    support: tuple[tuple[tuple[int, ...], Qsqrt3], ...],
) -> tuple[Qsqrt3, Qsqrt3, Qsqrt3]:
    return (
        sum(
            (weight * _global_h_coefficients(pattern)[0] for pattern, weight in support),
            Qsqrt3.zero(),
        ),
        sum(
            (weight * _global_h_coefficients(pattern)[1] for pattern, weight in support),
            Qsqrt3.zero(),
        ),
        sum(
            (weight * _global_h_coefficients(pattern)[2] for pattern, weight in support),
            Qsqrt3.zero(),
        ),
    )


def _evaluate_form(
    coefficients: tuple[Qsqrt3, Qsqrt3, Qsqrt3], theta: Qsqrt3,
) -> Qsqrt3:
    a_over_theta, constant, b_times_theta = coefficients
    return a_over_theta / theta + constant + b_times_theta * theta


def _verify_global_aspect(
    payload: Mapping[str, Any], summaries: tuple[CertificateSummary, ...],
) -> GlobalAspectSummary:
    raw = _require_mapping(payload.get("global_aspect"), "certificate table.global_aspect")
    if _exact_integer(raw.get("k"), "global_aspect.k") != 6:
        raise CertificateError("global_aspect.k: expected 6")
    rho = _exact_quadratic(raw.get("rho"), "global_aspect.rho")
    q_star = _exact_quadratic(raw.get("q_star"), "global_aspect.q_star")
    if rho != _RHO:
        raise CertificateError(f"global_aspect.rho={rho} differs from exact rho {_RHO}")
    if q_star != _Q_STAR:
        raise CertificateError(f"global_aspect.q_star={q_star} differs from exact q {_Q_STAR}")
    if rho <= 0 or rho >= 1:
        raise CertificateError("global_aspect.rho must satisfy 0<rho<1 exactly")
    by_case = {summary.case_key: summary for summary in summaries}
    rho_case = by_case.get((6, rho))
    if rho_case is None or rho_case.q != q_star:
        raise CertificateError("global_aspect: the (6,rho) certificate does not carry q_star")

    raw_coefficients = _require_mapping(
        raw.get("dual_form_coefficients"), "global_aspect.dual_form_coefficients"
    )
    raw_supports = _require_mapping(raw.get("dual_supports"), "global_aspect.dual_supports")
    if tuple(raw_coefficients) != _GLOBAL_FORM_NAMES or tuple(raw_supports) != _GLOBAL_FORM_NAMES:
        raise CertificateError("global_aspect: expected W_left, W_right, W_square in order")

    coefficients: dict[str, tuple[Qsqrt3, Qsqrt3, Qsqrt3]] = {}
    for name in _GLOBAL_FORM_NAMES:
        raw_values = raw_coefficients.get(name)
        if not isinstance(raw_values, list) or len(raw_values) != 3:
            raise CertificateError(f"global {name}: form must have three exact coefficients")
        observed = tuple(
            _exact_quadratic(value, f"global {name} form coefficient {index}")
            for index, value in enumerate(raw_values)
        )
        expected = _GLOBAL_FORM_COEFFICIENTS[name]
        if observed != expected:
            raise CertificateError(f"global {name}: coefficients {observed} differ from exact form {expected}")
        support = _verify_global_support(raw_supports.get(name), name)
        derived = _support_form(support)
        if derived != observed:
            raise CertificateError(f"global {name}: support does not derive the displayed form")
        coefficients[name] = observed

    inverse_rho = rho.reciprocal()
    intersection_points = (
        ("W_left", rho),
        ("W_square", rho),
        ("W_right", inverse_rho),
        ("W_square", inverse_rho),
    )
    for name, aspect in intersection_points:
        observed = _evaluate_form(coefficients[name], aspect)
        if observed != q_star:
            raise CertificateError(
                f"global {name}: value at theta={aspect} is {observed}, expected q_star={q_star}"
            )
    return GlobalAspectSummary(6, rho, q_star, _GLOBAL_FORM_NAMES, len(intersection_points))


def verify_payload(
    payload_or_path: Mapping[str, Any] | str | Path,
    *,
    require_approved_values: bool = True,
) -> tuple[CertificateSummary, ...]:
    """Verify all five square and one algebraic ``(k, theta)`` cases."""

    payload = _load_payload_object(payload_or_path)
    if payload.get("all_certificates_valid") is False:
        raise CertificateError("certificate table is marked invalid")
    raw_certificates = payload.get("certificates")
    if not isinstance(raw_certificates, list):
        raise CertificateError("certificate table.certificates must be a list")
    summaries = tuple(verify_certificate(record) for record in raw_certificates)
    by_case: dict[tuple[int, Qsqrt3], CertificateSummary] = {}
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
    _verify_global_aspect(payload, tuple(by_case[case_key] for case_key in expected_cases))
    return tuple(by_case[case_key] for case_key in expected_cases)


def run_corruption_checks(
    payload_or_path: Mapping[str, Any] | str | Path,
) -> tuple[CorruptionResult, ...]:
    """Require representative rational, surd, and global mutations to fail."""

    payload = deepcopy(dict(_load_payload_object(payload_or_path)))
    raw_certificates = payload.get("certificates")
    if not isinstance(raw_certificates, list) or not raw_certificates:
        raise CertificateError("cannot mutate an empty certificate table")
    cases: list[tuple[str, dict[str, Any], bool]] = []

    primal = deepcopy(raw_certificates[0])
    primal_matrix = primal["primal_D"]
    primal_matrix[0][0] = str(Fraction(primal_matrix[0][0]) + 1)
    primal_matrix[0][1] = str(Fraction(primal_matrix[0][1]) - 1)
    cases.append(("primal_centered_entry", primal, False))

    dual = deepcopy(raw_certificates[0])
    dual["dual_signed_support"][0]["weight"] = str(
        Fraction(dual["dual_signed_support"][0]["weight"]) + Fraction(1, 997)
    )
    cases.append(("dual_weight", dual, False))

    float_mutation = deepcopy(raw_certificates[0])
    float_mutation["objective_q"] = float(Fraction(float_mutation["objective_q"]))
    cases.append(("floating_objective", float_mutation, False))

    aspect_mutation = deepcopy(raw_certificates[0])
    aspect_mutation["theta"] = "2"
    cases.append(("aspect", aspect_mutation, False))

    normalization_mutation = deepcopy(raw_certificates[0])
    normalization_mutation["normalized_q"] = "1/(2*4!*(4-2)!)"
    cases.append(("normalization", normalization_mutation, False))

    alpha_mutation = deepcopy(raw_certificates[0])
    alpha_mutation["checks"]["square_alpha"] = "1"
    cases.append(("square_alpha", alpha_mutation, False))

    if len(raw_certificates) != 6:
        raise CertificateError("cannot run surd corruption checks without the (6,rho) record")
    surd_sign = deepcopy(raw_certificates[-1])
    rho_value = surd_sign.get("theta")
    if not isinstance(rho_value, Mapping) or set(rho_value) != {"a", "b"}:
        raise CertificateError("(6,rho) theta is not stored as a typed Q(sqrt(3)) pair")
    rho_value["b"] = str(-_exact_fraction(rho_value["b"], "surd sign mutation"))
    cases.append(("surd_sign", surd_sign, False))

    surd_coefficient = deepcopy(raw_certificates[-1])
    d_entry = surd_coefficient["primal_D"][0][0]
    if not isinstance(d_entry, Mapping) or set(d_entry) != {"a", "b"}:
        raise CertificateError("(6,rho) primal_D is not stored as typed Q(sqrt(3)) pairs")
    d_entry["b"] = str(_exact_fraction(d_entry["b"], "surd coefficient mutation") + 1)
    cases.append(("surd_coefficient", surd_coefficient, False))

    global_form = deepcopy(dict(payload))
    global_aspect = global_form.get("global_aspect")
    if not isinstance(global_aspect, dict):
        raise CertificateError("cannot mutate missing global_aspect data")
    coefficients = global_aspect.get("dual_form_coefficients")
    if not isinstance(coefficients, dict) or not isinstance(coefficients.get("W_left"), list):
        raise CertificateError("cannot mutate missing global dual-form data")
    coefficients["W_left"][0] = "2/3"
    cases.append(("global_dual_form", global_form, True))

    results: list[CorruptionResult] = []
    for name, record, whole_payload in cases:
        try:
            if whole_payload:
                verify_payload(record)
            else:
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
    quadratic_path = Path(__file__).with_name("quadratic.py")
    formula_bytes = formula_path.read_bytes() + b"\n--quadratic.py--\n" + quadratic_path.read_bytes()
    global_aspect = _verify_global_aspect(payload, summaries)
    return CertificateAuditReport(
        input_sha256=sha256(source_bytes).hexdigest(),
        formula_code_sha256=sha256(formula_bytes).hexdigest(),
        certificates=summaries,
        global_aspect=global_aspect,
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
    "GlobalAspectSummary",
    "Q_STAR",
    "RHO",
    "audit_certificate_path",
    "default_certificate_path",
    "run_corruption_checks",
    "verify_certificate",
    "verify_payload",
]
