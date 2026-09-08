from fractions import Fraction as F
from itertools import product, permutations
from pathlib import Path
import json
import color_words as m
count=0
for tau in permutations(range(4)):
 for alpha in m.compositions(4):
  for beta in m.compositions(4):
   defect=8-len(alpha)-len(beta)
   if defect not in (0,1):continue
   for signs in product((-1,1),repeat=len(alpha)):
    assert m.oriented_word_count(tau,alpha,beta,signs)==2**(4-defect)
    count+=1
rule=json.loads(Path(__file__).with_name('bond-moment-rule.json').read_text())
ends=[F(1,10),F(1,5),F(2,5),F(7,10),F(3,4),F(19,20)]
for coeffs in rule['polynomials']:
 vals=[]
 for x in ends:
  y=F(0)
  for c in coeffs:y=y*x+F(c)
  vals.append((y>0)-(y<0))
 assert vals==[-1,1,1,-1,-1,1]
out={'status':'pass','lower_defect_word_mask_checks':count,'cubic_endpoint_sign_checks':24,'scope':'finite exact identities supporting, not replacing, the all-size argument'}
Path(__file__).with_name('lower-defect-check.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
