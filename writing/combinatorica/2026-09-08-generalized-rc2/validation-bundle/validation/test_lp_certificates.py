"""Focused tests for exact fixed-k certificate verification."""

from __future__ import annotations

from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from validation.lp_certificates import (
    CertificateError,
    audit_certificate_path,
    default_certificate_path,
    run_corruption_checks,
    verify_certificate,
    verify_payload,
)


class ExactCertificateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.path = default_certificate_path(Path(__file__).resolve().parents[1])
        cls.payload = json.loads(cls.path.read_text(encoding="utf-8"))
        cls.report = audit_certificate_path(cls.path)

    def test_all_fixed_k_certificates_and_46944_patterns_are_exact(self) -> None:
        self.assertEqual(
            tuple((item.k, str(item.theta)) for item in self.report.certificates),
            ((4, "1"), (5, "1"), (6, "1"), (7, "1"), (8, "1"), (6, "6/7")),
        )
        self.assertEqual(self.report.total_patterns, 46944)
        self.assertEqual(
            tuple(str(item.normalized_constant) for item in self.report.certificates),
            (
                "1/144",
                "1/1152",
                "1/17280",
                "31/12700800",
                "109/1625702400",
                "419/7257600",
            ),
        )
        self.assertTrue(self.report.text().endswith("LP_CERTIFICATE_AUDIT_OK\n"))

    def test_square_dual_alpha_is_exact_and_does_not_claim_k6_optimality(self) -> None:
        self.assertEqual(
            tuple(item.square_alpha for item in self.report.certificates),
            (Fraction(0), Fraction(0), Fraction(-1, 5), Fraction(13, 42), Fraction(3, 8), None),
        )
        self.assertEqual(
            {
                item.k
                for item in self.report.certificates
                if item.square_alpha is not None and item.square_alpha >= 0
            },
            {4, 5, 7, 8},
        )
        self.assertIn("patterns_checked=46944 (=46224+720)", self.report.text())

    def test_deliberate_primal_dual_and_float_corruption_is_detected(self) -> None:
        results = run_corruption_checks(self.payload)
        self.assertEqual(
            tuple(result.name for result in results),
            (
                "primal_centered_entry",
                "dual_weight",
                "floating_objective",
                "aspect",
                "normalization",
                "square_alpha",
            ),
        )
        self.assertTrue(all(result.detected for result in results))

    def test_float_and_duplicate_pattern_inputs_fail_closed(self) -> None:
        floating = deepcopy(self.payload["certificates"][0])
        floating["objective_q"] = 0.5
        with self.assertRaisesRegex(CertificateError, "integer or slash rational"):
            verify_certificate(floating)

        duplicate = deepcopy(self.payload["certificates"][0])
        duplicate["dual_signed_support"][1]["tau"] = duplicate["dual_signed_support"][0]["tau"]
        with self.assertRaisesRegex(CertificateError, "duplicate"):
            verify_certificate(duplicate)

        aspect = deepcopy(self.payload["certificates"][0])
        aspect["theta"] = "2"
        with self.assertRaises(CertificateError):
            verify_certificate(aspect)

    def test_unsupported_k_fails_before_profile_enumeration(self) -> None:
        unsupported = deepcopy(self.payload["certificates"][0])
        unsupported["k"] = 1000
        with patch(
            "validation.lp_certificates.rectangular_normalized_leading_coefficients",
            side_effect=AssertionError("unsupported certificate triggered enumeration"),
        ) as enumerate_profile:
            with self.assertRaisesRegex(CertificateError, "unsupported k=1000"):
                verify_certificate(unsupported)
            enumerate_profile.assert_not_called()

    def test_certificate_set_rejects_missing_fixed_k_row(self) -> None:
        missing = deepcopy(self.payload)
        missing["certificates"].pop()
        with self.assertRaisesRegex(CertificateError, r"expected cases="):
            verify_payload(missing)


if __name__ == "__main__":
    unittest.main()
