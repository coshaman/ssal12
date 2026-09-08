from itertools import permutations
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from validation.profiles import _local_statistics
pats=list(permutations(range(4)));A=np.zeros((24,16));h0=[];h1=[]
for z,p in enumerate(pats):
 for i,j in enumerate(p):A[z,4*i+j]=1
 tx,ty,_,_,S=_local_statistics(p);U=sum(abs(p[i+1]-p[i])==1 for i in range(3))
 h0.append(float(F(tx+ty)-F(5,3)-F(2,3)*U));h1.append(float(F(2,3)*U-F(4,3)*S))
h0=np.array(h0);h1=np.array(h1)
for eta in (0,0.25,0.5,1,-1):
 g=h0+eta*h1
 o=linprog(np.r_[np.zeros(16),1],A_ub=np.vstack([np.c_[-A,-np.ones(24)],np.c_[A,-np.ones(24)]]),b_ub=np.r_[-g,g],A_eq=[np.r_[np.ones(16),0]],b_eq=[0],bounds=[(None,None)]*16+[(0,None)],method='highs')
 print('BOND_MODEL',eta,'core',max(abs(g))/96,'q',o.fun,'corrected',o.fun/96)
o=linprog(np.r_[np.zeros(17),1],A_ub=np.vstack([np.c_[-A,h1,-np.ones(24)],np.c_[A,-h1,-np.ones(24)]]),b_ub=np.r_[-h0,h0],A_eq=[np.r_[np.ones(16),0,0]],b_eq=[0],bounds=[(None,None)]*16+[(-1,1),(0,None)],method='highs')
print('JOINT_BOND_MODEL',o.success,'eta',o.x[-2],'q',o.fun,'normalized',o.fun/96)
from pathlib import Path
import json
rat=lambda x:F(float(x)).limit_denominator(1000000)
eta=rat(o.x[-2]);q=rat(o.fun);raw=[[rat(o.x[4*i+j]) for j in range(4)] for i in range(4)]
assert sum(map(sum,raw))==0
rs=list(map(sum,raw));cs=[sum(raw[i][j] for i in range(4)) for j in range(4)]
D=[[raw[i][j]-rs[i]/4-cs[j]/4 for j in range(4)] for i in range(4)]
g0=[];g1=[]
for p in pats:
 tx,ty,_,_,S=_local_statistics(p);U=sum(abs(p[i+1]-p[i])==1 for i in range(3))
 g0.append(F(tx+ty)-F(5,3)-F(2,3)*U);g1.append(F(2,3)*U-F(4,3)*S)
res=[g0[z]+eta*g1[z]-sum(D[i][j] for i,j in enumerate(p)) for z,p in enumerate(pats)]
assert eta==F(1,4) and q==F(1,2) and max(map(abs,res))==q
m=o.ineqlin.marginals;ws=[rat(-m[z]+m[24+z]) for z in range(24)]
assert sum(map(abs,ws))==1
mar=[sum(w for w,p in zip(ws,pats) if p[i]==j) for i in range(4) for j in range(4)]
assert len(set(mar))==1
assert sum(w*g for w,g in zip(ws,g0))==q and sum(w*g for w,g in zip(ws,g1))==0
alpha=sum(w*(F(sum(_local_statistics(p)[:2]))-F(8,3)) for p,w in zip(pats,ws))/2
out={'scope':'conditional corrected bond model, actual construction still needs independent proof','eta':str(eta),'q':str(q),'normalized':str(q/96),'D':[[str(v) for v in row] for row in D],'dual':[{'tau':''.join(str(i+1) for i in p),'weight':str(w)} for p,w in zip(pats,ws) if w],'alpha':str(alpha),'residuals':{''.join(str(i+1) for i in p):str(v) for p,v in zip(pats,res)}}
Path(__file__).with_name('bond-certificate.json').write_text(json.dumps(out,indent=2)+'\n')
print('EXACT_BOND_CONDITIONAL_PASS',eta,q,'alpha',alpha,'dual',out['dual'])
