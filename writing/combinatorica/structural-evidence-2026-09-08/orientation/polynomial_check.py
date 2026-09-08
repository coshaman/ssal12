from fractions import Fraction as F
from itertools import product, permutations
from math import factorial
from pathlib import Path
import importlib.util,json
src=str(Path(__file__).with_name('color_words.py'))
spec=importlib.util.spec_from_file_location('local_words',src);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
pats=list(permutations(range(4)));raw={p:{d:[F(0)]*5 for d in (2,3,4)} for p in pats}
for p in pats:
 for a in m.compositions(4):
  for b in m.compositions(4):
   if len(a)+len(b)!=6:continue
   for signs in product((-1,1),repeat=len(a)):
    poly=[F(1)]
    for sign in signs:
     nxt=[F(0)]*(len(poly)+1)
     for j,v in enumerate(poly):nxt[j]+=v/2;nxt[j+1]+=v*sign/2
     poly=nxt
    w=F(m.oriented_word_count(p,a,b,signs),factorial(len(a))*factorial(len(b)))
    for j,v in enumerate(poly):raw[p][len(a)][j]+=w*v
means={d:[sum(raw[p][d][j] for p in pats)/24 for j in range(5)] for d in (2,3,4)}
for p in pats:
 tx,ty,S=m.local_stats(p);U=m.bond_stat(p)
 expect={2:[F(tx)-F(4,3),0,0,0,0],3:[1-F(2,3)*U,F(2,3)*U-F(4,3)*S,0,0,0],4:[F(ty)-F(4,3),0,0,0,0]}
 for d in (2,3,4):
  for j in range(5):assert 12*(raw[p][d][j]-means[d][j])==expect[d][j],(p,d,j)
out={'status':'pass','patterns':24,'aspect_Laurent_powers':[-1,0,1],'mean_polynomial_degrees_checked':list(range(5)),'exact_coefficient_checks':24*3*5,'claim':'corrected k4 local vector is a formal identity in theta and eta; periodic-sign averaging and allsize argument are separate analytic steps'}
Path(__file__).with_name('bond-polynomial-check.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
