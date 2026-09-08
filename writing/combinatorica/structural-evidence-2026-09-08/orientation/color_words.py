from __future__ import annotations
from fractions import Fraction
from itertools import product, permutations
from math import factorial
from pathlib import Path


def compositions(n: int):
    for cuts in product((0, 1), repeat=n - 1):
        out=[]; cur=1
        for cut in cuts:
            if cut:
                out.append(cur); cur=1
            else:
                cur += 1
        out.append(cur)
        yield tuple(out)


def oriented_word_count(tau, alpha, beta, signs):
    """Exact color-word count for prescribed equality blocks.

    tau[i] is the Y rank of the point in final X position i.
    alpha is the X-coordinate composition; beta is the Y-coordinate composition.
    signs[q] is the row sign for X block q.  X coordinates are positive and
    increasing with q, so the Y tie key is (sign*c*x, c).
    """
    k=len(tau)
    xblock=[]
    for q,n in enumerate(alpha): xblock += [q]*n
    yblock=[]
    for q,n in enumerate(beta): yblock += [q]*n
    inv=[0]*k
    for i,j in enumerate(tau): inv[j]=i
    count=0
    for colors in product((-1,1), repeat=k):
        xok=True
        start=0
        for n in alpha:
            keys=[]
            for i in range(start,start+n):
                c=colors[i]; yb=yblock[tau[i]]
                keys.append((0, -yb-1, c) if c == 1 else (1, yb+1, c))
            if any(a >= b for a,b in zip(keys,keys[1:])):
                xok=False; break
            start += n
        if not xok: continue
        yok=True
        start=0
        for n in beta:
            keys=[]
            for j in range(start,start+n):
                i=inv[j]; c=colors[i]; q=xblock[i]+1
                z=signs[xblock[i]]*c*q
                keys.append((z,c))
            if any(a >= b for a,b in zip(keys,keys[1:])):
                yok=False; break
            start += n
        count += int(yok)
    return count


def avg_word_count(tau, alpha, beta, eta):
    ell=len(alpha)
    p=(1+eta)/2
    total=Fraction(0)
    for signs in product((-1,1), repeat=ell):
        plus=sum(s==1 for s in signs)
        prob=p**plus*(1-p)**(ell-plus)
        total += prob*oriented_word_count(tau,alpha,beta,signs)
    return total


def inv_tuple(tau):
    inv=[0]*len(tau)
    for i,j in enumerate(tau): inv[j]=i
    return tuple(inv)


def local_stats(tau):
    k=len(tau); inv=inv_tuple(tau)
    tx=sum(tau[i+1] != max(tau[i],tau[i+1],tau[i+2]) for i in range(k-2))
    ty=sum(inv[i+1] != max(inv[i],inv[i+1],inv[i+2]) for i in range(k-2))
    H=[]; V=[]
    for i,v in enumerate(tau):
        H.append(int(i<k-1 and tau[i+1]<v)-int(i>0 and tau[i-1]<v))
        V.append(int(v<k-1 and inv[v+1]<i)-int(v>0 and inv[v-1]<i))
    S=sum(a*b for a,b in zip(H,V))
    return tx,ty,S


def raw_defect2(tau, eta, theta=Fraction(1)):
    k=len(tau); total=Fraction(0)
    for alpha in compositions(k):
        for beta in compositions(k):
            if 2*k-len(alpha)-len(beta) != 2: continue
            w=avg_word_count(tau,alpha,beta,eta)
            total += w * theta**len(alpha) / (factorial(len(alpha))*factorial(len(beta)))
    return total


def centered(vals):
    avg=sum(vals,Fraction(0))/len(vals)
    return [v-avg for v in vals],avg


def proposed_h(tau, eta, theta=Fraction(1)):
    tx,ty,S=local_stats(tau); k=len(tau)
    mu=Fraction(2*(k-2),3)
    return (Fraction(tx)-mu)/theta + theta*(Fraction(ty)-mu) + eta*(1-Fraction(k,k-1)*S)


def bond_stat(tau):
    return sum(abs(tau[i+1]-tau[i]) == 1 for i in range(len(tau)-1))


def corrected_h(tau, eta, theta=Fraction(1)):
    tx,ty,S=local_stats(tau); k=len(tau)
    mu=Fraction(2*(k-2),3)
    return ((Fraction(tx)-mu)/theta + theta*(Fraction(ty)-mu) + 1
            - Fraction(k,k-1)*eta*S
            - Fraction(k,2*(k-1))*(1-eta)*bond_stat(tau))


def all_report():
    pats=list(permutations(range(4)))
    rows=[]
    for eta in (Fraction(1),Fraction(-1),Fraction(7,16),Fraction(0)):
        raw=[raw_defect2(t,eta) for t in pats]
        cen,avg=centered(raw)
        pred=[proposed_h(t,eta)/12 for t in pats] # theta=1 raw m^6 coefficient
        diffs=[a-b for a,b in zip(cen,pred)]
        rows.append((eta,avg,max(abs(d) for d in diffs),[( ''.join(str(x+1) for x in t),r,c,p,d) for t,r,c,p,d in zip(pats,raw,cen,pred,diffs) if d]))
    return rows

if __name__=='__main__':
    for eta,avg,err,bad in all_report():
        print('eta',eta,'raw_average',avg,'max_exact_difference',err,'bad_count',len(bad))
        for rec in bad[:30]: print(' ',rec)
    pats=list(permutations(range(4)))
    for eta in (Fraction(1),Fraction(-1),Fraction(0),Fraction(7,16)):
        raw=[raw_defect2(t,eta) for t in pats]
        cen,_=centered(raw)
        diff=[12*c-corrected_h(t,eta) for t,c in zip(pats,cen)]
        print('CORRECTED_K4',eta,'max_h_difference',max(abs(d) for d in diff),'bad_count',sum(d != 0 for d in diff))
    for theta in (Fraction(1,2),Fraction(2)):
        for eta in (Fraction(1),Fraction(-1),Fraction(7,16)):
            raw=[raw_defect2(t,eta,theta) for t in pats]
            cen,_=centered(raw)
            diff=[Fraction(96)*c/Fraction((2*theta)**3)-corrected_h(t,eta,theta)
                   for t,c in zip(pats,cen)]
            print('THETA_CHECK',theta,eta,'max_h_difference',max(abs(d) for d in diff),
                  'bad_count',sum(d != 0 for d in diff))
    print('LOCAL COUNTS eta=+1/-1 for defect-two composition pairs; nonzero differences shown')
    for tau in permutations(range(4)):
        # print a compact diagnostic for the four classes after averaging
        parts=[]
        for alpha in compositions(4):
            for beta in compositions(4):
                if 8-len(alpha)-len(beta)==2:
                    wplus=avg_word_count(tau,alpha,beta,Fraction(1))
                    wminus=avg_word_count(tau,alpha,beta,Fraction(-1))
                    if wplus!=wminus:
                        parts.append((alpha,beta,wplus,wminus))
        if parts:
            print('pattern',''.join(str(x+1) for x in tau),'sign-sensitive',parts)
