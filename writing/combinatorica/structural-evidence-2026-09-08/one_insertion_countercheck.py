"""Direct exact one-insertion probe; enumerates old triples, no asymptotics."""
from itertools import combinations,permutations
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import json
C={1342:1,1423:1,3241:1,4213:1,1243:-2,3412:-1,4321:-1}
FOUR={1243:-1,1423:1,3241:1,3421:-1}
rows=[]
for a in (2,3,4):
    old=[(F(x),F(y),c) for x in range(1,a+1) for y in range(1,a+1) for c in (-1,1)]
    for h,l in [(0,0),(0,1),(1,1),(1,2),(2,1),(a,a)]:
        ins=(F(h)+F(1,3), F(l)+F(1,4),0)
        counts=Counter()
        for triple in combinations(old,3):
            ps=triple+(ins,)
            xp=sorted(ps,key=lambda p:(p[0],-p[2]*p[1],p[2]))
            yp=sorted(ps,key=lambda p:(p[1],p[2]*p[0],p[2]))
            yr={p:i+1 for i,p in enumerate(yp)}
            code=int(''.join(str(yr[p]) for p in xp));counts[code]+=1
        c7=sum(C.get(p,0)*v for p,v in counts.items())
        c4=sum(FOUR.get(p,0)*v for p,v in counts.items())
        rows.append({'a':a,'h':h,'l':l,'point':list(map(str,ins[:2])),'seven_contrast':c7,'four_contrast':c4,'counts':dict(sorted(counts.items()))})
print('NONZERO_CONTRASTS',[(r['a'],r['h'],r['l'],r['seven_contrast'],r['four_contrast']) for r in rows if r['seven_contrast'] or r['four_contrast']])
p=Path(__file__).with_suffix('.json');p.write_text(json.dumps({'scope':'Exact finite single-insertion count, including coordinate collisions','rows':rows},indent=2)+'\n')
print(p)
