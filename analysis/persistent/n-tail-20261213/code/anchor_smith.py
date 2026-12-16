# OPENBLAS_NUM_THREADS=1 python3 -I -B code/anchor_smith.py
"""One distinguished orbit, rank errors, and exact precision of geometric powers."""
from itertools import product
from collections import Counter
from math import prod,lcm,comb,factorial,gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from fold_gap import vp
from random import Random
from sympy import primerange
C=Counter()
rng=Random(77)

def smith(Q,p,t):
    m=p**t
    A=[[z%m for z in row] for row in Q]
    vals=[]
    while A:
        g,i,j=min((min(vp(z,p),t),i,j) for i,row in enumerate(A) for j,z in enumerate(row))
        if g==t:
            vals.extend([t]*len(A));break
        vals.append(g)
        u=p**g
        v=A.pop(i)
        a=pow(v[j]//u,-1,m)
        A=[[(z-w[j]//u*a*v[h])%m for h,z in enumerate(w) if h!=j] for w in A]
    assert vals==sorted(vals)
    return vals

def local(p,q,d0,e,N,z,L):
    k=L*N
    b=k//8
    M=2*L
    f=d0//q
    T=M*e
    m=p**T
    Q=[[pow(z,i*j,m) for j in range(k)] for i in range(k)]
    v=smith(Q,p,T)
    ex=[(i//f)*e+vp(factorial(i//f),p) for i in range(k)]
    assert v==ex and max(v)<T
    C['last']+=max(v)==T-e
    C['tables']+=1
    for beta in (0,b):
        R=[[rng.randrange(m) for j in range(k)] for h in range(beta)]
        S=[[rng.randrange(m) for h in range(beta)] for i in range(k)]
        P=[[v+sum(a*T0[j] for a,T0 in zip(S[i],R)) for j,v in enumerate(row)] for i,row in enumerate(Q)]
        vv=smith(P,p,T)
        for a in range(k-beta):
            assert v[a]<=vv[a+beta] and vv[a]<=v[a+beta]
        assert vv.count(T)<=beta
        assert sum(vv[:k-b])>=e*sum(max(0,k-b-beta-t*N) for t in range(1,M+1))
        assert sum(vv[:k-b])>=e*k*L*3//16
        C['errors']+=1
    # sharp anchor loss: zero out the last b invariant directions by zeroing b columns
    v2=smith([v[:k-b]+[0]*b for v in Q],p,T)
    assert v2.count(T)==b
    C['sharp']+=1

def check(p,d,q):
    f=d//q
    a,b=9**q,25**q
    e=min(vp(9**d-1,p),vp(25**d-1,p))
    good=[s for s in range(5) if fk.order(a*b**s%p,p)==f and vp((a*b**s)**f-1,p)==e]
    assert good
    C['p_check']+=1
    C['choice_'+str(good[0])]+=1
    if f<=5 and d<=140:
        for N in sorted(set([f,2*f-1])):
            z=a*b**good[0]
            local(p,q,d,e,N,z,4)
    # direct Taylor tails around the torsion lift
    for t in (2,5,8):
        m=p**(e*t);z=pow(a*b**good[0],1,m)
        u=pow(z,p**(e*t),m)
        assert pow(u,f,m)==1 and (z-u)%p**e==0
        for i in (t,t+1,3*t,100*t+7):
            assert (pow(z,i,m)-sum(comb(i,h)*pow(u,i-h,m)*(z-u)**h for h in range(t)))%m==0
            C['taylor']+=1

for p in primerange(11,20000):
    if p%4!=3:continue
    d=lcm(fk.order(9%p,p),fk.order(25%p,p))
    t=d
    while t%3==0:t//=3
    while t%5==0:t//=5
    if t==1 and d<1600:
        for q in range(1,d+1):
            if d%q==0:check(p,d,q)
# synthetic repeated roots, including p below 2L
for p,d,z in [(3,2,8),(5,2,24),(7,3,2),(11,5,3),(13,3,3)]:
    assert fk.order(z%p,p)==d
    for a in (0,1):
        w=z**(p**a)
        e=vp(w**d-1,p)
        for L in (4,5):
            if ((L*d-1)//d)*e+vp(factorial(L-1),p)>=2*L*e:continue
            local(p,1,d,e,d,w,L)
            C['power_ex']+=e>1
for N in range(1,51):
    for L in range(4,128):
        k=N*L;b=k//8
        assert 16*sum(max(0,k-2*b-t*N) for t in range(1,L+1))>=3*k*L
        C['constants']+=1
print(C)
