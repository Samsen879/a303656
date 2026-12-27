#!/usr/bin/env python3
"""Here (requires SymPy): python3 -I -B code/repeated_cost.py"""
from pathlib import Path
from math import comb,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from collections import Counter
from jet_cost import F,scalar,one,series,T,jet,vector,primitive,CRT,size,permutations,combinations
from syzygy import power
def order(Q,P):
    if not Q:return 10**5
    ret=0
    while not Q.rem(P):
        ret+=1;Q=Q.exquo(P)
    return ret
def mul(q,t,p):
    u=0
    while u<=q.degree() and not int(jet(q,u).eval(t))%p:u+=1
    return u

def test(m,P,Y,d,r,st):
    S=(1,Y);n=d+1
    A=[one-s*T for s in S];O=prod(A)
    # Start with simultaneous modular solutions.
    C=[]
    for i in range(n):
        lifts=[scalar(A[0]**((p-1)//m*(d-i))*A[1]**((p-1)//m*i),(-1)**i*comb(d,i)) for p in P]
        C.append(vector([CRT(P,[int(h.nth(j)) for h in lifts]) for j in range(max(f.degree() for f in lifts)+1)]))
    for p in P:
        H=(p-1)//m
        for l in range(r):
            V=sum(i**l *a*A[0]**(H*i)*A[1]**(H*(d-i)) for i,a in enumerate(C))
            assert all(int(v)%p==0 for v in V.all_coeffs())
    # Give K(z,v) order R in z at v=0 to precision r in v.
    Z=T+one;R=9
    s=[F(x,1+x) for x in S]
    rs=[power((i,d-i),s,m,R) for i in range(n)]
    M=prod(P)*prod(x.denominator for a in rs for x in a)
    C=[M//prod(P)*c*Z**R+sum((-1)**i*comb(d,i)*int(M*a)*Z**j for j,a in enumerate(rs[i])) for i,c in enumerate(C)]
    def row(j):
        U=[]
        for i in range(n):
            a,b=series(F(-i,m),S[0],j),series(F(i-d,m),S[1],j)
            U.append(sum(jet(C[i],j-v-w)*A[0]**(j-v)*A[1]**(j-w)*int(m**(2*j)*a[v]*b[w])
                         for v in range(j+1) for w in range(j+1-v)))
        return U
    V=[row(j) for j in range(n)]
    W=sum((-1)**sum(q[i]>q[j] for i,j in combinations(range(n),2))*
          prod(V[i][q[i]] for i in range(n)) for q in permutations(range(n)))
    assert W
    roots={p:[t for t in range(p) if (1-t)%p and pow(1-t,(p-1)//m,p)==pow(1-Y*t,(p-1)//m,p)] for p in P}
    for j in range(n):
        for p in P:
            for t in roots[p]:
                assert mul(sum(V[j]),t,p)>=r
    Q=[sum(v) for v in V]+[sum(row(j)) for j in range(n,R+1)]
    first=[next(j for j,q in enumerate(Q) if order(q,Z)<i) for i in range(1,r+1)]
    assert all(j>=R-i+1 for i,j in enumerate(first,1))
    assert order(W,Z)>=sum(max(j-(i-1)-(n-1),0) for i,j in enumerate(first,1))
    st['jets']+=len(first);st['extra']+=sum(max(0,j-2*n) for j in first)
    st['W']+=1
    # Check the modular rank charge on repeated irreducible factors.
    q=next(q for q in Q if q)
    paid=Counter()
    for P0,e in q.factor_list()[1]:
        if not O.rem(P0):continue
        for i in range(1,min(r,e)+1):
            j=next(j for j,g in enumerate(Q) if order(g,P0)<i)
            a=order(Q[j],P0)
            V0=Q[j].exquo(P0**a)
            h=abs(int(P0.resultant(V0)))
            assert h and h<=size(P0)**V0.degree()*size(V0)**P0.degree()
            for p,ts in roots.items():
                if all(int(v)%p==0 for v in q.all_coeffs()):continue
                for t in ts:
                    w=mul(P0,t,p)
                    if not w:continue
                    l=min(w,max(r-(i-1)*w,0))
                    assert mul(V0,t,p)>=l and h%p**l==0
                    h//=p**l
                    paid[p,t]+=l
                    st['charged']+=l;st['layers']+=l>0
    for p,ts in roots.items():
        if all(int(v)%p==0 for v in q.all_coeffs()):continue
        for t in ts:
            assert paid[p,t]>=r
            st['roots']+=1
if __name__=='__main__':
    assert __debug__
    st=Counter()
    for m,P in [(3,[7,19]),(5,[11,31])]:
        for Y in (9,25):
            for d in range(2,min(4,m)):
                test(m,P,Y,d,d,st)
    print(st)
