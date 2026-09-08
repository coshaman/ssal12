"""Exact finite and symbolic certificate for one 16-block boundary candidate.
No claim concerning arbitrary boundary rows. Run with Python >=3.10, stdlib only.
"""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from functools import lru_cache
from math import comb, factorial
from pathlib import Path
import hashlib, json

K = 4
TAUS = tuple(permutations(range(K)))
ZERO = (F(0),)

def add(a, b):
    return trim(tuple((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
                      for i in range(max(len(a), len(b)))))

def trim(a):
    a = list(a)
    while len(a) > 1 and not a[-1]:
        a.pop()
    return tuple(a)

def scale(a, c):
    return trim(tuple(c*x for x in a))

def mul(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim(out)

def binpoly(a, d):
    out = (F(1),)
    for j in range(d):
        out = mul(out, add(a, (F(-j),)))
    return scale(out, F(1, factorial(d)))

def ev(a, t):
    return sum(c*t**i for i, c in enumerate(a))

def comps(k):
    for mask in product((0, 1), repeat=k-1):
        values = []; last = 0
        for i, cut in enumerate(mask+(1,)):
            if cut:
                values.append(i+1-last); last = i+1
        yield tuple(values)

COMPS = tuple(comps(K))

def levels(a):
    return tuple(i+1 for i, count in enumerate(a) for _ in range(count))

@lru_cache(None)
def weight(tau, alpha, beta):
    """Count sign assignments by actual manuscript key comparisons."""
    xs, by = levels(alpha), levels(beta)
    ys = tuple(by[v] for v in tau)
    inv = tuple(tau.index(j) for j in range(K))
    count = 0
    for cs in product((-1, 1), repeat=K):
        xkeys = tuple((xs[i], -cs[i]*ys[i], cs[i]) for i in range(K))
        ykeys = tuple((ys[i], cs[i]*xs[i], cs[i]) for i in inv)
        count += all(xkeys[i] < xkeys[i+1] and ykeys[i] < ykeys[i+1] for i in range(K-1))
    return count

@lru_cache(None)
def block_sq(required, q):
    """Polynomial for ordered column choices in 16 blocks, each of length t.
    Within one block, d ordered levels have binomial(t,d) possibilities.
    Empty blocks may not contain ranks required to belong to the partial row.
    """
    dp = [(F(1),)] + [ZERO]*q
    for block in range(16):
        occupied = block.bit_count() % 2 == 0
        nd = [ZERO]*(q+1)
        for s in range(q+1):
            for d in range(q-s+1):
                if occupied or not any(i in required for i in range(s, s+d)):
                    nd[s+d] = add(nd[s+d], mul(dp[s], binpoly((F(0), F(1)), d)))
        dp = nd
    return dp[q]

def finite_sq(b, row, required, q):
    dp = [1]+[0]*q
    for y in range(1, b+1):
        for s in range(q, 0, -1):
            if s-1 not in required or y in row:
                dp[s] += dp[s-1]
    return dp[q]

def exact_profile(a, b, row):
    result = {}
    for tau in TAUS:
        total = 0
        for alpha in COMPS:
            p = len(alpha)
            for beta in COMPS:
                q = len(beta); by = levels(beta)
                req = frozenset(by[tau[i]]-1 for i in range(K-alpha[-1], K))
                total += weight(tau, alpha, beta)*(comb(a, p)*comb(b, q)
                          + comb(a, p-1)*finite_sq(b, row, req, q))
        result[tau] = total
    return result

def direct_profile(a, b, row):
    cells = [(x, y) for x in range(1, a+1) for y in range(1, b+1)]
    cells += [(a+1, y) for y in sorted(row)]
    pts = [(x, y, c) for x, y in cells for c in (-1, 1)]
    pts.sort(key=lambda p: (p[0], -p[2]*p[1], p[2]))
    ysorted = sorted(pts, key=lambda p: (p[1], p[2]*p[0], p[2]))
    yrank = {p:i for i, p in enumerate(ysorted)}
    out = dict.fromkeys(TAUS, 0)
    for chosen in combinations(pts, K):
        vals = [yrank[p] for p in chosen]; ordered = sorted(vals)
        out[tuple(ordered.index(v) for v in vals)] += 1
    return out

def main():
    direct_cases = [(1, 2, {1}), (2, 2, set()), (2, 3, {1, 3}), (3, 2, {2})]
    for a, b, row in direct_cases:
        assert exact_profile(a, b, row) == direct_profile(a, b, row)
    # Independent subset enumeration validates every required-rank mask at t=1.
    row16 = {j+1 for j in range(16) if j.bit_count() % 2 == 0}
    for q in range(1, 5):
        for mask in product((0, 1), repeat=q):
            req = frozenset(i for i, v in enumerate(mask) if v)
            brute = sum(all(cols[i] in row16 for i in req) for cols in combinations(range(1, 17), q))
            assert ev(block_sq(req, q), 1) == brute
    profiles = {}
    core_choose = {d: binpoly((F(0), F(16)), d) for d in range(5)}
    for tau in TAUS:
        total = ZERO
        for alpha in COMPS:
            p = len(alpha)
            for beta in COMPS:
                q = len(beta); by = levels(beta)
                req = frozenset(by[tau[i]]-1 for i in range(K-alpha[-1], K))
                term = add(mul(core_choose[p], core_choose[q]), mul(core_choose[p-1], block_sq(req, q)))
                total = add(total, scale(term, weight(tau, alpha, beta)))
        profiles[tau] = total
    n_poly = (F(0), F(16), F(512))
    total_subsets = binpoly(n_poly, 4)
    assert trim(tuple(sum(p[i] if i < len(p) else 0 for p in profiles.values()) for i in range(9))) == total_subsets
    target = scale(total_subsets, F(1, 24))
    dev = {tau: add(p, scale(target, -1)) for tau, p in profiles.items()}
    assert all(len(p) <= 7 for p in dev.values()), 'Unexpected >N^3 term'
    leading = {tau: (p[6] if len(p) > 6 else F(0))/512**3 for tau, p in dev.items()}
    maximum = max(map(abs, leading.values()))
    contrast_coeffs = {'1342':1, '1423':1, '3241':1, '4213':1, '1243':-2, '3412':-1, '4321':-1}
    code = lambda tau: ''.join(str(i+1) for i in tau)
    contrast = sum(contrast_coeffs.get(code(tau), 0)*v for tau, v in leading.items())
    # A separate finite integer DP matches every symbolic profile at t=1 and t=3.
    for t in (1, 3):
        row = {j*t+r for j in range(16) if j.bit_count()%2 == 0 for r in range(1, t+1)}
        f = exact_profile(16*t, 16*t, row)
        assert all(ev(profiles[tau], t) == f[tau] for tau in TAUS)
        assert max(abs(F(sum(y <= z for y in row))-F(z, 2)) for z in range(16*t+1)) == F(t, 2)
    src = Path('/home/jihoon/paper_ssal/ssal12/writing/combinatorica')
    result = {
        'status':'pass', 'scope':'Exact certificate for only the 16 equal-width Thue-Morse block row; not a universal row obstruction',
        'source_sha256':{name:hashlib.sha256((src/name).read_bytes()).hexdigest() for name in ('main.tex','sharp_four.tex','main.pdf')},
        'a_b':'16*t', 'row_mass':'8*t', 'N':'512*t^2+16*t',
        'max_prefix_discrepancy':'t/2 = b/32; NOT bounded uniformly in b',
        'max_discrepancy_limit':str(maximum), 'maximizers':[code(tau) for tau, v in leading.items() if abs(v)==maximum],
        'contrast_limit':str(contrast), 'baseline':str(F(1,144)), 'worse_than_baseline':maximum>F(1,144),
        'leading_vector':{code(tau):str(v) for tau,v in leading.items()},
        'deviation_polynomials_in_t':{code(tau):list(map(str,p)) for tau,p in dev.items()},
        'direct_small_cases':len(direct_cases), 'all_required_masks_at_t1':30, 'symbolic_finite_crosschecks_t':[1,3],
        'proof_basis':'Each of 16 constant-occupancy blocks contributes binomial(t,d) to consecutive-rank choices; exact sign-order weights and composition formula yield displayed polynomials for every positive integer t.'
    }
    out=Path(__file__).with_suffix('.json'); out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('leading_vector','deviation_polynomials_in_t')},indent=2))

if __name__ == '__main__':
    main()
