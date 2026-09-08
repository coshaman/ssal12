"""Solver-free exact checker of the recovered k=4,...,8 LP certificates.
Checks primal feasibility and a matching signed dual bound using the active
repository's normalized square-leading formula, rather than the LP generator.
"""
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import sys, json, hashlib

ROOT=Path('/home/jihoon/paper_ssal/ssal12')
sys.path.insert(0,str(ROOT))
from validation.profiles import rectangular_normalized_leading_coefficients

def verify(record):
    k=record['k']; scale=2*factorial(k)*factorial(k-2)
    g={t:v*scale for t,v in rectangular_normalized_leading_coefficients(k,F(1)).items()}
    q=F(record['objective_q']); D=[[F(v) for v in row] for row in record['primal_D']]
    assert len(D)==k and all(len(row)==k for row in D)
    assert sum(map(sum,D))==0
    residual={t:v-sum(D[i][j] for i,j in enumerate(t)) for t,v in g.items()}
    assert max(map(abs,residual.values()))==q
    support={tuple(int(c)-1 for c in entry['tau']):F(entry['weight']) for entry in record['dual_signed_support']}
    assert len(support)==len(record['dual_signed_support'])
    assert all(t in g for t in support)
    assert sum(map(abs,support.values()))==1
    marginals={sum(v for t,v in support.items() if t[i]==j) for i in range(k) for j in range(k)}
    assert len(marginals)==1
    assert sum(v*g[t] for t,v in support.items())==q
    # Since the marginal is constant and sum(D)=0, the signed contrast kills
    # every admissible additive correction. Its l1=1 certifies lower bound q.
    return {'k':k,'q':str(q),'normalized_constant':str(q/scale),'patterns':len(g),'dual_support':len(support),'verified':True}

def main():
    p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('exact_lp_certificates.json')
    payload=json.loads(p.read_text()); results=[verify(r) for r in payload['certificates']]
    # Perturb a primal in the centered space and a dual separately.
    from copy import deepcopy
    mutations=[]
    bad=deepcopy(payload['certificates'][0]); D=bad['primal_D']
    D[0][0]=str(F(D[0][0])+100);D[0][1]=str(F(D[0][1])-100)
    mutations.append(bad)
    bad=deepcopy(payload['certificates'][0]);c=bad['dual_signed_support'][0]
    c['weight']=str(F(c['weight'])+F(1,997));mutations.append(bad)
    for bad in mutations:
        try: verify(bad)
        except AssertionError: pass
        else: raise AssertionError('Invalid certificate accepted')
    w=ROOT/'writing/combinatorica'
    report={'status':'pass','scope':'Exact finite square-aspect additive LP only, not realizability or all-size theorem verification',
            'input_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
            'current_source_sha256':{n:hashlib.sha256((w/n).read_bytes()).hexdigest() for n in ('main.tex','sharp_four.tex','main.pdf')},
            'formula_code_sha256':hashlib.sha256((ROOT/'validation/profiles.py').read_bytes()).hexdigest(),
            'certificates':results,'negative_mutations_detected':len(mutations)}
    Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__': main()
