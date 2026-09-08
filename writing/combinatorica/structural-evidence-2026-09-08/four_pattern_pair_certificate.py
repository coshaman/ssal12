"""Independent exact pair-vector and four-pattern-dual certificate.
This checks a leading-profile relaxation, not mesoscopic remainder estimates.
H uses grouped atoms, increasing y order within equal x, parallel self-pairs.
"""
from itertools import combinations_with_replacement,permutations
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib
import sympy as s
ROOT=Path('/home/jihoon/paper_ssal/ssal12');sys.path.insert(0,str(ROOT))
from validation.profiles import _local_statistics
PAT=list(permutations(range(1,5)))

def volume(g,gaps):
    a,b=g
    return gaps[a]*gaps[b]/(2 if a==b else 1)

def order(g,old,q):
    out=[]
    for i in range(3):
        out.extend(z for pos,z in zip(g,old) if pos==i)
        if i<2:out.append(q[i])
    return out

def pair(a,b):
    u,v=a;U,V=b
    if u>U:return pair(b,a)
    xgap=(u,U-u,1-U)
    qy=(0,1) if v<=V else (1,0)
    lo,hi=(v,V) if v<=V else (V,v)
    ygap=(lo,hi-lo,1-hi)
    out: dict[tuple[int, ...], s.Expr] = {p:s.Integer(0) for p in PAT}
    # Label old points by x-order, and enumerate their two possible y-orders.
    for gx in combinations_with_replacement(range(3),2):
        ox=order(gx,(2,3),(0,1))
        for gy in combinations_with_replacement(range(3),2):
            for oldy in ((2,3),(3,2)):
                oy=order(gy,oldy,qy);yr={z:i+1 for i,z in enumerate(oy)}
                p=tuple(yr[z] for z in ox)
                out[p]+=2*volume(gx,xgap)*volume(gy,ygap)
    out={p:s.simplify(v) for p,v in out.items()}
    assert s.simplify(sum(out.values(), s.Integer(0))-1)==0
    return out

H=[(s.Integer(0),s.Rational(1,2)+sgn/(2*s.sqrt(3))) for sgn in (-1,1)]
H += [(s.Integer(1),s.Rational(1,2)+sgn/(2*s.sqrt(2))) for sgn in (-1,0,1)]
A: dict[tuple[int, ...], s.Expr] = {p:s.Integer(0) for p in PAT}
for i,a in enumerate(H):
    for j in range(i,len(H)):
        P=pair(a,H[j]);w=s.Rational(1,2) if i==j else s.Integer(1)
        for p,v in P.items():A[p]+=w*v
A={p:s.simplify(v) for p,v in A.items()};assert s.simplify(sum(A.values())-s.Rational(25,2))==0
B={p:s.simplify(v-s.Rational(25,48)) for p,v in A.items()}
cert=Path(__file__).with_name('h_pair_full_certificate.txt')
if not cert.exists():cert=Path('/home/jihoon/tmp/tasks/ssal-current-mesoscopic-resolution/h_pair_full_certificate.txt')
seen=set()
for line in cert.read_text().splitlines():
    if '; B=A-25/48=' in line:
        code,expr=line.split(': ',1);p=tuple(map(int,code));seen.add(p)
        rhs=s.sympify(expr.split('; B=A-25/48=')[1]);assert s.simplify(B[p]-rhs)==0
assert seen==set(PAT)
c={(1,2,4,3):F(-1,4),(1,4,2,3):F(1,4),(3,2,4,1):F(1,4),(3,4,2,1):F(-1,4)}
assert sum(map(abs,c.values()))==1 and sum(c.values())==0
assert all(sum(w for p,w in c.items() if p[i]==j)==0 for i in range(4) for j in range(1,5))
stats={p:_local_statistics(tuple(j-1 for j in p)) for p in c}
assert sum(c[p]*v[0] for p,v in stats.items())==0
assert sum(c[p]*v[1] for p,v in stats.items())==0
assert sum(c[p]*v[4] for p,v in stats.items())==F(-1,2)
# Therefore c dot h(theta)/96 = -(4/3)*(-1/2)/96 =1/144 at every aspect.
pair_dual=s.simplify(sum((s.Rational(w.numerator,w.denominator)*B[p] for p,w in c.items()), s.Integer(0)))
assert s.simplify(pair_dual-(15+4*s.sqrt(3)-12*s.sqrt(2))/96)==0
# Exact positivity: sqrt(3)>1 and sqrt(2)<3/2 imply numerator>15+4-18=1.
seven={(1,3,4,2):1,(1,4,2,3):1,(3,2,4,1):1,(4,2,1,3):1,(1,2,4,3):-2,(3,4,1,2):-1,(4,3,2,1):-1}
c7=s.simplify(sum((w*B[p] for p,w in seven.items()), s.Integer(0)))
assert s.simplify(c7-(s.sqrt(3)-2)/2)==0
result={'status':'pass','scope':'Natural grouped H continuum pair direction and exact dual obstruction, not a finite-N asymptotic construction',
        'patterns_independently_matched':24,'pair_chambers_checked':15,
        'four_pattern_dual':{''.join(map(str,p)):str(w) for p,w in c.items()},
        'core_contraction_all_aspects':'1/144','additive_annihilation':True,
        'H_pair_contraction':str(pair_dual),'strictly_positive':True,
        'seven_pair_contraction':str(c7),
        'consequence':'For beta>=0 and any centered additive correction, max|core+beta*B+additive| >=1/144+beta*(15+4sqrt(3)-12sqrt(2))/96. Natural grouped H pair direction cannot improve the baseline.',
        'source_sha256':{n:hashlib.sha256((ROOT/'writing/combinatorica'/n).read_bytes()).hexdigest() for n in ('main.tex','sharp_four.tex','main.pdf')}}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
