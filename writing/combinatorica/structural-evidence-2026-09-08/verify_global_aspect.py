from __future__ import annotations
from fractions import Fraction as F
from itertools import permutations
from math import factorial
from pathlib import Path
import json, sys
import sympy as sp
sys.path.insert(0, '/home/jihoon/paper_ssal/ssal12')
from validation.profiles import _local_statistics

K=6
U=sp.symbols('u', positive=True)
PATS=list(permutations(range(K)))

def h_terms(tau):
    tx,ty,_,_,s=_local_statistics(tau)
    return F(tx)-F(8,3), F(1)-F(6,5)*s, F(ty)-F(8,3)

def sr(x): return sp.Rational(x.numerator,x.denominator)
def enc(s): return tuple(int(c)-1 for c in s)
def h_expr(tau):
    a,c,b=h_terms(tau)
    return sr(a)/U+sr(c)+sr(b)*U

def build_D(xs):
    D=[[None]*K for _ in range(K)]
    for i in range(K-1):
        for j in range(K-1): D[i][j]=xs[i*5+j]
    for i in range(5): D[i][5]=-sum(D[i][j] for j in range(5))
    for j in range(5): D[5][j]=-sum(D[i][j] for i in range(5))
    D[5][5]=sum(D[i][j] for i in range(5) for j in range(5))
    return D

def assign(D,tau): return sum(D[i][tau[i]] for i in range(K))

active='-123456 -123465 -126453 +135642 +136425 +145236 +162534 +253146 +256314 +263154 -265413 +364125 +364251 +413526 +413562 +435261 +451362 +514623 +521463 +524631 +541362 +625314 +632541 +641352 -654312 -654321'.split()
tsquare=sp.Rational(12,5)-sp.Rational(1,5)*(U+1/U)
xs=sp.symbols('x0:25'); D0=build_D(xs)
rows=[]; rhs=[]; labels=[]; rank=0
for label in active:
    sign=1 if label[0]=='+' else -1
    tau=enc(label[1:])
    row_expr=assign(D0,tau)
    row=[sp.expand(row_expr).coeff(x) for x in xs]
    newrank=sp.Matrix(rows+[row]).rank()
    if newrank>rank:
        rows.append(row)
        rhs.append(sp.expand(h_expr(tau)-sign*tsquare))
        labels.append(label); rank=newrank
    if rank==25: break
assert rank==25
sol=sp.Matrix(rows).inv()*sp.Matrix(rhs)
D_u=build_D(list(sol))

s3=sp.sqrt(3)
def qfield(expr):
    z=sp.radsimp(sp.expand(expr))
    z=sp.collect(z,s3,evaluate=True)
    b=sp.simplify(z.coeff(s3))
    a=sp.simplify(z-b*s3)
    assert a.is_Rational and b.is_Rational, (expr,z,a,b)
    return a,b

def sign_q(expr):
    a,b=qfield(expr)
    if a==0: return 0 if b==0 else (1 if b>0 else -1)
    if b==0: return 1 if a>0 else -1
    if a>0 and b>0: return 1
    if a<0 and b<0: return -1
    cmp=a*a-3*b*b
    if cmp==0: return 0
    if a>0: return 1 if cmp>0 else -1
    return -1 if cmp>0 else 1

rho=2-sp.Rational(2,3)*s3
q=sp.Rational(111,60)+sp.Rational(5,60)*s3
assert sp.simplify((sp.Rational(8,5)+1/(3*rho))-q)==0
assert sp.simplify((sp.Rational(12,5)-(rho+1/rho)/5)-q)==0
D_rho=[[sp.simplify(x.subs(U,rho)) for x in row] for row in D_u]
residuals=[]
for tau in PATS:
    h=sp.simplify(h_expr(tau).subs(U,rho))
    r=sp.simplify(h-assign(D_rho,tau))
    residuals.append((tau,r))
    assert sign_q(q-r)>=0, (tau,'upper',r,q-r,qfield(q-r))
    assert sign_q(q+r)>=0, (tau,'lower',r,q+r,qfield(q+r))
assert any(sp.simplify(q-r)==0 or sp.simplify(q+r)==0 for _,r in residuals)
assert all(sp.simplify(sum(row))==0 for row in D_rho)
assert all(sp.simplify(sum(D_rho[i][j] for j in range(K)))==0 for i in range(K))
assert all(sp.simplify(sum(D_rho[i][j] for i in range(K)))==0 for j in range(K))

supports={
 'W_left': {enc(s):F(1,6) for s in ['135642','256314','364251','413526','521463','642135']},
 'W_right': {enc(s):F(1,6) for s in ['162534','253146','326415','435261','514623','641352']},
 'W_square': {enc(s):F(w) for s,w in [('123456','-1/10'),('136425','1/10'),('152463','1/10'),('253146','1/10'),('364251','1/10'),('413526','1/10'),('524631','1/10'),('625314','1/10'),('641352','1/10'),('654321','-1/10')]},
}
def support_form(W):
    out=[F(0),F(0),F(0)]
    for tau,w in W.items():
        for j,z in enumerate(h_terms(tau)): out[j]+=w*z
    return tuple(out)
def marginals(W):
    return [sum((w for tau,w in W.items() if tau[i]==j),F(0)) for i in range(K) for j in range(K)]
forms={name:tuple(str(x) for x in support_form(W)) for name,W in supports.items()}
for name,W in supports.items():
    assert sum(abs(w) for w in W.values())==1
    assert len(set(marginals(W)))==1
assert forms['W_left']==('1/3','8/5','0')
assert forms['W_right']==('0','8/5','1/3')
assert forms['W_square']==('-1/5','12/5','-1/5')

out={
 'kind':'exact algebraic primal/dual certificate for global k=6 aspect minimum',
 'k':6,
 'rho':'2-2*sqrt(3)/3',
 'rho_numeric':str(sp.N(rho,16)),
 'q':'(111+5*sqrt(3))/60',
 'q_numeric':str(sp.N(q,16)),
 'normalization_A':2*factorial(6)*factorial(4),
 'normalized_q':'(111+5*sqrt(3))/2073600',
 'primal_basis_rank':rank,
 'basis_active':labels,
 'D_as_function_of_u':[[str(sp.factor(x)) for x in row] for row in D_u],
 'D_at_rho':[[str(x) for x in row] for row in D_rho],
 'dual_forms_h_coefficients_a_over_u_c_bu':forms,
 'dual_supports':{name:[[''.join(str(x+1) for x in tau),str(w)] for tau,w in W.items()] for name,W in supports.items()},
 'checks':{
   'patterns_checked':len(PATS),
   'primal_all_720_rows_exact':True,
   'primal_attains_q':True,
   'primal_centered':True,
   'primal_zero_row_column_sums':True,
   'dual_l1_all_one':True,
   'dual_assignment_marginals_constant':True,
   'dual_objectives':{
      'W_left':'8/5+1/(3*u)',
      'W_right':'8/5+u/3',
      'W_square':'12/5-(u+1/u)/5',
   },
   'rho_intersection_exact':True,
 }
}
path=Path('/home/jihoon/tmp/tasks/ssal-gen2-structural/k6_global_aspect_certificate.json')
path.write_text(json.dumps(out,indent=2)+'\n')
print('K6_GLOBAL_ASPECT_CERTIFICATE_OK')
print('basis_rank',rank,'basis_rows',len(labels))
print('patterns_checked',len(PATS),'active_rows_at_rho',sum(sp.simplify(q-r)==0 or sp.simplify(q+r)==0 for _,r in residuals))
print('rho',rho,'~',sp.N(rho,16))
print('q',q,'~',sp.N(q,16))
print('normalized',sp.simplify(q/(2*factorial(6)*factorial(4))))
print('dual_forms',forms)
