from pathlib import Path
import json
import sympy as s
p=Path(__file__).with_name('bond-certificate.json');data=json.loads(p.read_text())
D=s.Matrix([[s.Rational(v) for v in row] for row in data['D']])
A=s.Matrix([[s.binomial(3,j)*(s.Rational(i,3)**j)*(1-s.Rational(i,3))**(3-j) for i in range(4)] for j in range(4)])
T=-s.Rational(3,8)*D;P=s.eye(4)-s.ones(4)/4
G=A.inv()*T
assert P*T*P==T and G*s.ones(4,1)==s.zeros(4,1)
z=s.symbols('z')
for copies in range(1,13):
 polys=[]
 for i in range(4):
  beta=[s.Rational(3,4)+G[i,j]/copies for j in range(4)]
  mu1=(beta[1]+2*beta[2]+3*beta[3])/3;mu2=beta[2]/3+beta[3];mu3=beta[3]
  f=s.Poly(z**3-mu1*z**2+(mu1**2-mu2)*z/2-(mu1**3-3*mu1*mu2+2*mu3)/6,z)
  polys.append(f)
 valid=all(f.count_roots(0,1)==3 and f.discriminant()>0 and f.eval(0)!=0 and f.eval(1)!=0 for f in polys)
 print('ROOT_RULE',copies,'mass',12*copies,'valid',valid)
 if valid:
  assert P*(A*(s.ones(4)*s.Rational(3*copies,4)+G))*P==T
  ints=[list(map(str,f.clear_denoms()[1].primitive()[1].all_coeffs())) for f in polys]
  out={'scope':'explicit moment rule for corrected bond-model LP; orientation leading proof separate','copies':copies,'even_mass':12*copies,'odd_mass':12*copies+5,'polynomials':ints,'group_deviation':[[str(G[i,j]) for j in range(4)] for i in range(4)],'centered_moment':[[str(T[i,j]) for j in range(4)] for i in range(4)],'intervals':[str(f.intervals(eps=s.Rational(1,10000))) for f in polys]}
  Path(__file__).with_name('bond-moment-rule.json').write_text(json.dumps(out,indent=2)+'\n')
  print(json.dumps(out,indent=2));break
else:raise RuntimeError('no bounded rule in tested range')
