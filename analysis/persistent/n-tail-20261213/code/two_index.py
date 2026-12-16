#!/usr/bin/env python3
"""Here (SymPy): python3 -I -B code/two_index.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product,combinations,permutations
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from index_mod import CRT
from jet_cost import T,one,jet,vector,primitive,radical,size
from syzygy import series,cleared
from energy import fk

def sample(P,m,r,offset,st):
    cen=one-T
    E=list(product(range(2),repeat=2))
    U={};roots={}
    for p in P:
        assert (p-1)%r==(p-1)%m==0
        H=(p-1)//m;f=(p-1)//r
        x=(1+offset+p//4)%(p-2)+2
        t=pow(x,-1,p)
        s=t*(1-x)%p
        U[p]=[(t*T)**(f*b)*((t*pow(s,-1,p)%p)*cen)**(H*a) for a,b in E]
        roots[p]=[y for y in range(2,p) if pow(t*y,f,p)==1 and pow(t*pow(s,-1,p)*(1-y),H,p)==1]
        assert x in roots[p] and all(not any((int(w.eval(y))-1)%p for w in U[p]) for y in roots[p])
    # Two syzygies per p with four nonzero columns, and Q_0 = 0.
    B={}
    for p in P:
        a,b,c,d=U[p]
        B[p]=[b-c+2*(b-d),c-a+2*(d-a),a-b,2*(a-b)]
    C=[]
    for i in range(4):
        degree=max(B[p][i].degree() for p in P)
        C.append(vector([CRT(P,[int(B[p][i].nth(j)) for p in P]) for j in range(degree+1)]))
    assert all(C)
    C[-1]=-sum(C[:-1])
    for p in P:
        assert not any(int(v)%p for v in sum(x*y for x,y in zip(C,U[p])).all_coeffs())
        st['identities']+=1
    def row(j):
        out=[]
        for A,(a,b) in zip(C,E):
            J=series(F(-b,r),-1,j)
            K=series(F(-a,m),1,j)
            out.append(sum(jet(A,j-i-k)*T**(j-i)*cen**(j-k)*cleared((m*r)**(2*j)*J[i]*K[k])
                        for i in range(j+1) for k in range(j-i+1)))
        return out
    rows=[row(j) for j in range(4)]
    W=sum((-1)**sum(q[i]>q[j] for i,j in combinations(range(4),2))*
          prod(rows[i][q[i]] for i in range(4)) for q in permutations(range(4)))
    assert W
    st['Wronskian']+=1
    assert not sum(rows[0])
    Q=next(sum(L) for L in rows if sum(L))
    for p in P:
        for x in roots[p]:
            assert all(int(sum(R).eval(x))%p==0 for R in rows)
            st['roots']+=1
            st['Q nonzero mod p']+=any(int(v)%p for v in Q.all_coeffs())
    # Check pricing by first lost divisor across all primes at once.
    g=radical(Q)
    g=g.exquo(g.gcd(T*cen))
    for j in range(10):
        h=sum(row(j))
        v=g.gcd(h)
        z=primitive(g.exquo(v))
        if z.degree()>0:
            R=abs(int(h.resultant(z)))
            assert R>0 and R<=size(h)**z.degree()*size(z)**h.degree()
            for p in P:
                count=sum(not z.eval(i)%p and not h.eval(i)%p for i in range(2,p))
                assert R%p**count==0
                st['res roots']+=count
        g=v
        if g.degree()==0:break
    else:raise ArithmeticError

def constants():
    b=10**6
    assert 3**2*96*10**4<3**2*b
    assert F(1056*9*32,b)<F('.31')
    assert F(80*3*32,10**15)<F('.0001')
    assert 2*9*F(1,32)<8
    assert F((b+1)**5,16)<10**30
    assert 6*F(b+1,10**8)<1
    assert 96*F(1,b)*3**2<F(1,1000)
    assert 3*F(1,1000)<F(1,50)
    # Sample actual pairs and normalize finite-field cosets individually.
    st=Counter()
    for p in fk.inert_primes(5,151):
        h,g=fk.periods(p);H,f=max(h,g),min(h,g)
        u,v=(9,25) if H==h else (25,9)
        for c in fk.CLASSES:
            x,y=3**c[0],5**c[1]
            if h!=H:x,y=y,x
            for z in (1,2,(x+y)%p):
                if not z: continue
                t=z*pow(y,-1,p)%p;s=x*pow(y,-1,p)%p
                pts=fk.fibre(p,c,z)
                R={pow(v,j,p)*pow(t,-1,p)%p for i,j in (pts if h==H else [(b,a) for a,b in pts])}
                assert len(R)==len(pts)
                assert R=={j for j in range(2,p) if pow(j*t,f,p)==1 and pow((1-j)*t*pow(s,-1,p),H,p)==1}
                st['native roots']+=len(R)
                st['native cases']+=1
    print(st)
if __name__=='__main__':
    assert __debug__
    constants();st=Counter()
    for m,r,P in ((2,2,(7,11,19)),(2,6,(7,19,31)),(3,5,(31,61)),(6,10,(31,61))):
        for d in range(3):sample(P,m,r,d,st)
    print(st)
