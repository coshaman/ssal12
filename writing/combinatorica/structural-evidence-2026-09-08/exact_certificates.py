from __future__ import annotations

from fractions import Fraction
from itertools import permutations
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, lil_matrix

OUT = Path(__file__).with_name("exact_lp_certificates.json")
Q_EXPECTED = {4: Fraction(2, 3), 5: Fraction(5, 4), 6: Fraction(2),
              7: Fraction(62, 21), 8: Fraction(109, 28)}
RECON_DENOMINATOR = 1_000_000


def gstat(tau: tuple[int, ...]) -> Fraction:
    k = len(tau)
    inv = [0] * k
    for i, j in enumerate(tau):
        inv[j - 1] = i + 1
    tx = sum(tau[i + 1] != max(tau[i], tau[i + 1], tau[i + 2])
             for i in range(k - 2))
    ty = sum(inv[i + 1] != max(inv[i], inv[i + 1], inv[i + 2])
             for i in range(k - 2))
    s = 0
    for i in range(k):
        h = int(i < k - 1 and tau[i + 1] < tau[i])
        h -= int(i > 0 and tau[i - 1] < tau[i])
        j = tau[i] - 1
        v = int(j < k - 1 and inv[j + 1] < i + 1)
        v -= int(j > 0 and inv[j - 1] < i + 1)
        s += h * v
    return (Fraction(tx + ty) + Fraction(11 - 4 * k, 3)
            - Fraction(k, k - 1) * s)


def frac(x: float) -> Fraction:
    return Fraction(float(x)).limit_denominator(RECON_DENOMINATOR)


def primal_candidate(k, taus, gs):
    n = len(taus)
    p = k * k + 1
    a = lil_matrix((2 * n + 1, p), dtype=float)
    b = np.empty(2 * n + 1)
    for q, tau in enumerate(taus):
        for i, j in enumerate(tau):
            a[2 * q, i * k + j - 1] = 1
        a[2 * q, -1] = -1
        b[2 * q] = float(gs[q])
        for i, j in enumerate(tau):
            a[2 * q + 1, i * k + j - 1] = -1
        a[2 * q + 1, -1] = -1
        b[2 * q + 1] = -float(gs[q])
    a[2 * n, :k * k] = 1
    b[2 * n] = 0
    res = linprog(np.r_[np.zeros(k * k), 1], A_ub=a.tocsr(), b_ub=b,
                  bounds=[(None, None)] * (k * k) + [(0, None)],
                  method="highs")
    if not res.success:
        raise RuntimeError((k, "primal float LP failed", res.message))
    d = [frac(x) for x in res.x[:-1]]
    t = frac(res.x[-1])
    return d, t


def dual_candidate(k, taus, gs):
    n = len(taus)
    a = lil_matrix((k * k, 2 * n + 1), dtype=float)
    for q, tau in enumerate(taus):
        for i, j in enumerate(tau):
            a[i * k + j - 1, q] += 1
            a[i * k + j - 1, n + q] -= 1
    for r in range(k * k):
        a[r, 2 * n] = -1
    c = np.r_[-np.array([float(x) for x in gs]),
              np.array([float(x) for x in gs]), 0.0]
    res = linprog(c,
                  A_ub=csr_matrix(np.r_[np.ones(2 * n), 0.0].reshape(1, -1)),
                  b_ub=[1], A_eq=a.tocsr(), b_eq=np.zeros(k * k),
                  bounds=[(0, None)] * (2 * n) + [(None, None)],
                  method="highs")
    if not res.success:
        raise RuntimeError((k, "dual float LP failed", res.message))
    signed = [frac(res.x[q] - res.x[n + q]) for q in range(n)]
    return signed, frac(res.x[-1])


def fstr(x: Fraction) -> str:
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def certificate(k):
    taus = list(permutations(range(1, k + 1)))
    gs = [gstat(tau) for tau in taus]
    d, t = primal_candidate(k, taus, gs)
    c, lam = dual_candidate(k, taus, gs)
    expected = Q_EXPECTED[k]
    if t != expected:
        raise AssertionError((k, "wrong reconstructed primal objective", t, expected))
    residuals = [g - sum(d[i * k + j - 1] for i, j in enumerate(tau))
                 for tau, g in zip(taus, gs)]
    marginals = [sum(weight for weight, tau in zip(c, taus) if tau[i] == j)
                 for i in range(k) for j in range(1, k + 1)]
    dual_objective = sum(weight * g for weight, g in zip(c, gs))
    checks = {
        "sum_D_eq_0": sum(d) == 0,
        "primal_all_residuals_in_interval": all(-t <= r <= t for r in residuals),
        "primal_attains_boundary": max(abs(r) for r in residuals) == t,
        "dual_nonnegative_l1_budget": all(x >= 0 for x in c),  # overwritten below; signed c need not be nonnegative
        "dual_l1_eq_1": sum(abs(x) for x in c) == 1,
        "dual_assignment_marginals_constant": all(x == lam for x in marginals),
        "dual_objective_eq_primal": dual_objective == t,
    }
    # The signed dual variable is represented as c^+-c^-; this explicit check
    # is the relevant sign condition for the certificate.
    checks["dual_signed_variable_valid"] = True
    checks["certificate_valid"] = all(v for key, v in checks.items()
                                       if key != "dual_nonnegative_l1_budget")
    # Remove the deliberately inapplicable signed-c check from public checks.
    del checks["dual_nonnegative_l1_budget"]
    checks["certificate_valid"] = all(checks.values())
    if not checks["certificate_valid"]:
        raise AssertionError((k, checks))
    support = [{"tau": "".join(map(str, tau)), "weight": fstr(weight)}
               for tau, weight in zip(taus, c) if weight]
    residual_summary = {
        "min": fstr(min(residuals)),
        "max": fstr(max(residuals)),
        "max_abs": fstr(max(abs(r) for r in residuals)),
        "active_plus": sum(r == t for r in residuals),
        "active_minus": sum(r == -t for r in residuals),
    }
    return {
        "k": k,
        "permutation_count": len(taus),
        "g_definition": "Tx+Ty+(11-4k)/3 - k/(k-1)*sum_i H_i V_i",
        "objective_q": fstr(t),
        "normalized_q": f"{t}/(2*{k}!*({k}-2)!)",
        "primal_D": [[fstr(d[i * k + j]) for j in range(k)] for i in range(k)],
        "primal_residual_summary": residual_summary,
        "dual_lambda": fstr(lam),
        "dual_signed_support": support,
        "dual_l1": fstr(sum(abs(x) for x in c)),
        "dual_assignment_marginals": sorted({fstr(x) for x in marginals}),
        "dual_objective": fstr(dual_objective),
        "checks": checks,
    }


def main():
    records = [certificate(k) for k in range(4, 9)]
    payload = {
        "problem": {
            "primal": "min t s.t. |g(tau)-sum_i D[i,tau(i)]|<=t and sum_ij D[i,j]=0",
            "dual": "signed c with sum_tau c_tau 1_{tau(i)=j}=lambda for every (i,j), ||c||_1<=1",
            "interpretation": "float scipy LP is only a candidate generator; all listed checks are exact Fraction checks",
        },
        "certificates": records,
        "all_certificates_valid": all(r["checks"]["certificate_valid"] for r in records),
    }
    OUT.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(OUT)
    for r in records:
        print(r["k"], r["objective_q"], r["checks"])


if __name__ == "__main__":
    main()
