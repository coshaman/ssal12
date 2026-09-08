"""Tests for finite source-to-validation agreement with the active displays."""

from __future__ import annotations

from hashlib import sha256
from pathlib import Path
import unittest

from validation.manuscript_agreement import (
    ManuscriptAgreementError,
    audit_sources,
    default_source_paths,
    parse_fixed_k_optima_table,
    parse_sharp_four_source,
    parse_square_polynomial_table,
    run_mutation_checks,
)
from validation.lp_certificates import Q_STAR, RHO


ROOT = Path(__file__).resolve().parents[1]
MAIN, SHARP = default_source_paths(ROOT)

class ManuscriptAgreementTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.main_bytes = MAIN.read_bytes()
        cls.sharp_bytes = SHARP.read_bytes()
        cls.main_source = cls.main_bytes.decode("utf-8")
        cls.sharp_source = cls.sharp_bytes.decode("utf-8")

    def test_active_display_reads_four_contrast_and_fixed_k_table(self) -> None:
        parsed = parse_sharp_four_source(self.sharp_source)
        self.assertEqual(
            dict(parsed.contrast.weights),
            {"1243": -1, "1423": 1, "3241": 1, "3421": -1},
        )
        fixed = parse_fixed_k_optima_table(self.sharp_source)
        self.assertEqual(
            tuple((row.k, str(row.theta)) for row in fixed.rows),
            ((4, "1"), (5, "1"), (6, "1"), (7, "1"), (8, "1"), (6, str(RHO))),
        )
        self.assertEqual(str(fixed.rows[0].q), "2/3")
        self.assertEqual(fixed.aliases.rho, RHO)
        self.assertEqual(fixed.aliases.q_star, Q_STAR)
        self.assertEqual(fixed.rows[-1].q, Q_STAR)
        self.assertEqual(fixed.rows[-1].normalized, Q_STAR / 34560)

    def test_source_audit_compares_fixed_k_table_to_exact_certificates(self) -> None:
        report = audit_sources(self.main_source, self.sharp_source)
        self.assertEqual(
            report.main_sha256,
            sha256(self.main_source.encode("utf-8")).hexdigest(),
        )
        self.assertEqual(
            report.sharp_four_sha256,
            sha256(self.sharp_bytes).hexdigest(),
        )
        self.assertEqual(len(report.sharp.ledger.levels), 24)
        self.assertEqual(len(report.table.rows), 6)
        self.assertEqual(len(report.fixed_k_optima.rows), 6)
        self.assertEqual(sum(item.patterns for item in report.certificates), 46944)
        self.assertTrue(report.text().endswith("MANUSCRIPT_AGREEMENT_OK\n"))

    def test_in_memory_negative_checks_detect_every_representative_mutation(self) -> None:
        results = run_mutation_checks(self.main_source, self.sharp_source)
        self.assertEqual(
            tuple(result.name for result in results),
            (
                "D_entry",
                "C_entry",
                "ledger_entry",
                "contrast_coefficient",
                "square_polynomial_coefficient",
                "square_normalization",
                "fixed_k_case",
                "fixed_k_theta",
                "fixed_k_q",
                "fixed_k_normalization",
                "k6_alias_surd_sign",
                "k6_alias_surd_coefficient",
                "k6_alias_unsupported_syntax",
                "k6_alias_prefix",
                ),
        )
        self.assertTrue(all(result.detected for result in results))
        self.assertEqual(MAIN.read_bytes(), self.main_bytes)
        self.assertEqual(SHARP.read_bytes(), self.sharp_bytes)

    def test_unsupported_fixed_k_forms_fail_loudly(self) -> None:
        mutated = self.sharp_source.replace(r"\dfrac{2}{3}", r"\tfrac{2}{3}", 1)
        with self.assertRaisesRegex(
            ManuscriptAgreementError,
            r"fixed-k optimum table row 1 q_k\(theta\): unsupported or missing",
        ):
            parse_fixed_k_optima_table(mutated)

        mutated = self.sharp_source.replace(r"\dfrac{2}{3}", r"\dfrac23", 1)
        with self.assertRaisesRegex(
            ManuscriptAgreementError,
            r"fixed-k optimum table row 1 q_k\(theta\): unsupported or missing",
        ):
            parse_fixed_k_optima_table(mutated)

        mutated = self.sharp_source.replace(r"\dfrac{2}{3}", r"\frac{2}{3}", 1)
        with self.assertRaisesRegex(
            ManuscriptAgreementError,
            r"fixed-k optimum table row 1 q_k\(theta\): unsupported or missing",
        ):
            parse_fixed_k_optima_table(mutated)

        mutated = self.sharp_source.replace(
            "q_k(\\theta)/(2k!(k-2)!)",
            "q_k(\\theta)/[2k!(k-2)!]",
            1,
        )
        with self.assertRaisesRegex(
            ManuscriptAgreementError,
            r"fixed-k optimum table: unsupported or missing",
        ):
            parse_fixed_k_optima_table(mutated)

    def test_unsupported_matrix_and_square_forms_fail_loudly(self) -> None:
        mutated_sharp = self.sharp_source.replace(r"\begin{pmatrix}", r"\begin{bmatrix}", 1)
        with self.assertRaisesRegex(ManuscriptAgreementError, r"D matrix: unsupported or missing"):
            parse_sharp_four_source(mutated_sharp)

        mutated_main = self.main_source.replace(
            r"\frac{144}{m^2(m^2-1)}",
            r"\frac{144}{m^{2}(m^2-1)}",
            1,
        )
        with self.assertRaisesRegex(
            ManuscriptAgreementError,
            r"square polynomial table: unsupported or missing",
        ):
            parse_square_polynomial_table(mutated_main)

    def test_unsupported_polynomial_form_fails_loudly(self) -> None:
        mutated = self.main_source.replace("-5(4m^2-9)", "-5(4m^2-9)+0", 1)
        with self.assertRaisesRegex(
            ManuscriptAgreementError,
            r"square polynomial table: unsupported or missing",
        ):
            parse_square_polynomial_table(mutated)

    def test_unsupported_k6_alias_forms_fail_loudly(self) -> None:
        mutated = self.sharp_source.replace(
            r"\frac{111+5\sqrt3}{60}",
            r"\dfrac{111+5\sqrt3}{60}",
            1,
        )
        with self.assertRaisesRegex(
            ManuscriptAgreementError,
            r"k6 aspect aliases q_star: unsupported or missing",
        ):
            parse_fixed_k_optima_table(mutated)

        mutated = self.sharp_source.replace(r"q_*/34560", r"\frac{q_*}{34560}", 1)
        with self.assertRaisesRegex(
            ManuscriptAgreementError,
            r"fixed-k optimum table",
        ):
            parse_fixed_k_optima_table(mutated)

        mutated = self.sharp_source.replace(r"\rho=2-", r"1+\rho=2-", 1)
        with self.assertRaisesRegex(
            ManuscriptAgreementError,
            r"k6 aspect aliases: unsupported or missing",
        ):
            parse_fixed_k_optima_table(mutated)


if __name__ == "__main__":
    unittest.main()
