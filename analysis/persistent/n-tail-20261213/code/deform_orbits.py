#!/usr/bin/env python3
"""Here: python3 -I -B -S code/deform_orbits.py"""
from collections import Counter
from itertools import product
from math import comb, gcd, prod, lcm
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from centered_products import fk,indices,piv,rsum
from quiet_torsion import subgroup

def multi(m,s):
    if not m:
        yield ()
        return
    for j in range(s+1):
        for v in multi(m-1,s-j):
            yield (j,)+v

def orbit(p,L):
    d=lcm(fk.order(9,p),fk.order(25,p))
    d//=gcd(d,L)
    v=subgroup(p,d)
    log={pow(v,i,p):i for i in range(d)}
    return d,log[pow(9,L,p)],log[pow(25,L,p)]

def test(raw,L,s,out):
    o=[orbit(p,L) for p in raw]
    m=len(o)
    assert len({d for d,_,_ in o})==m
    a,b=9**L,25**L
    W=list(multi(2*m,s))
    M=comb(s+2*m,s)
    assert len(W)==M
    Y=[(w,u) for w in W for u in indices(s-sum(w))]
    assert len(Y)==comb(2*m+2+s,s)
    load=[0]*m
    for w,u in Y:
        for i in range(m):
            if w[2*i]==w[2*i+1]==0:load[i]+=1
    assert load==[M]*m
    out['readouts']+=len(Y)
    out['weight copies']+=sum(load)
    # Exact substitution of a product of moving polynomials, truncated at degree s.
    for mask in product(range(2),repeat=m):
        for w,u in Y:
            # A = (a,b), after shift W+U the ith factor is
            # A_j^d (1+U_j)^d - (1+U_j+W_ij)^d.
            Q=prod(p for i,p in enumerate(raw) if not any(w[2*i:2*i+2]))
            c={(0,0):1}
            for i,((d,_,_),t) in enumerate(zip(o,mask)):
                z=w[2*i+t]
                h=(a,b)[t]**d
                g=Counter()
                if not w[2*i+1-t]:
                    for V,r in c.items():
                        for j in range(u[t]-V[t]+1):
                            key=(V[0]+(t==0)*j,V[1]+(t==1)*j)
                            g[key]+=r*((h*comb(d,j) if not z else 0)-comb(d,z)*comb(max(d-z,0),j))
                c=g
            z=c.get(u,0)
            assert z%Q==0
            out['divisions']+=1
            out['nontrivial']+=bool(z and Q>1)
    # For smaller systems use the full moving matrix plus the readouts.
    if s>2 or m>2:return
    rows=[(i,d,t,k,h) for i,(d,t,k) in enumerate(o) for h in range(sum(gcd(j,d)==1 for j in range(d)))]
    p=1000003
    for T in range(1,50):
        B=list(product(range(T+1),repeat=2))
        V=[[rsum(d,x*t+y*k+h) for x,y in B] for i,d,t,k,h in rows]
        if len(piv(V,p))==len(rows):break
    assert len(piv(V,p))==len(rows)
    R=T+1
    T=max(2*R-1,R+s)
    B=list(product(range(T+1),repeat=2))
    X=list(product(B,W))
    data=[]
    for alpha in W:
        for i,d,t,k,h in rows:
            q=[]
            for (x,y),z in X:
                v=tuple(f-e for f,e in zip(alpha,z))
                if min(v)<0 or any(v[:2*i]+v[2*i+2:]):q.append(0)
                else:q.append(rsum(d,x*t+y*k+h)*comb(x,v[2*i])*comb(y,v[2*i+1]))
            data.append(q)
    for l,r in product(range(2),repeat=2):
        cols=[j for j,((x,y),_) in enumerate(X) if l*R<=x<(l+1)*R and r*R<=y<(r+1)*R]
        assert len(piv([[q[j] for j in cols] for q in data],p))==len(data)
        out['basis tests']+=1
    out['rows']+=len(data)
    for w,u in Y:
        q=[]
        for (x,y),z in X:
            if any(f>e for f,e in zip(w,z)):
                q.append(0);continue
            v=[u[t]+sum(w[t::2])-sum(z[t::2]) for t in [0,1]]
            if min(v)<0:q.append(0);continue
            q.append(pow(a,x,p)*pow(b,y,p)*comb(x,v[0])*comb(y,v[1])*prod(comb(e,f) for e,f in zip(z,w)))
        data.append(q)
    assert len(piv(data,p))==len(data)
    out['ranks']+=1
    out['extra rows']+=len(Y)

def cardinality(out):
    rng=Random(31)
    for t in range(2,30):
        C=Counter(a+b for a,b in product(range(t),repeat=2))
        S=sum(z*z for z in C.values())
        assert 3*S==t*(2*t*t+1) and 4*S<=3*t**3
        out['moments']+=1
    for r,t in product([1,2,3],[2,3,4]):
        for _ in range(6):
            F=Counter({(0,)*r:1})
            for j in range(4):
                while True:
                    B=[[rng.randint(-1,1) for i in range(r)] for k in range(r)]
                    if len(piv(B,101))==r:break
                for v in B:
                    G=Counter()
                    for w,z in F.items():
                        for k in range(t):G[tuple(x+k*y for x,y in zip(w,v))]+=z
                    F=G
            assert 4**r*max(F.values())<=3**r*t**(3*r)
            out['max fibre']+=1

def main():
    C=Counter()
    for raw in ([7],[11],[7,11],[7,11,19],[7,11,19,23]):
        for s in range(1,5):
            test(raw,1,s,C)
    for raw in ([7,11],[11,19,23]):
        for s in (1,2,4):test(raw,2,s,C)
    cardinality(C)
    print(C)
if __name__=='__main__':main()
