#!/usr/bin/env python3
"""Here: python3 -I -B -S code/character.py"""
from itertools import product
from math import isqrt,comb
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fac

def rem(f,g,p):
    f=list(f)
    while len(f)>=len(g):
        a=f.pop()
        for i,b in enumerate(g[:-1]):
            f[len(f)-len(g)+1+i]=(f[len(f)-len(g)+1+i]-a*b)%p
    return tuple(f)

def modpoly(p,n):
    if n==1:return (0,1)
    for g in product(range(p),repeat=n):
        if g[0]==0:continue
        G=g+(1,)
        if all(any(rem(G,h+(1,),p)) for d in range(1,n//2+1) for h in product(range(p),repeat=d)):return G
    assert False
def extension(p,n,t,log,Q):
    G=modpoly(p,n)
    q=p**n
    def mul(x,y):
        a=[0]*(2*n-1)
        for i,v in enumerate(x):
            for j,w in enumerate(y):
                a[i+j]=(a[i+j]+v*w)%p
        return rem(a,G,p)
    def norm(x):
        s=(q-1)//(p-1)
        a=(1,)+(0,)*(n-1)
        while s:
            if s&1:a=mul(a,x)
            x=mul(x,x);s//=2
        assert not any(a[1:])
        return a[0]
    D=Counter()
    for x in product(range(p),repeat=n):
        A=[norm(((x[0]-a)%p,)+x[1:]) for a in t]
        if all(A):D[tuple(log[v]%Q for v in A)]+=1
    assert sum(D.values())==q-len(t)
    return D
def main_test(p,Q,t,N,st):
    r=len(t);W=Q**r
    assert Q in (2,3,5,7)
    gen=next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in fac(p-1)))
    log={pow(gen,i,p):i for i in range(p-1)}
    T=[None]+[extension(p,n,t,log,Q) for n in range(1,N+1)]
    D=T[1]
    for j in product(range(Q),repeat=r):
        assert (D[j]*W-(p-r))**2<=(r-1)**2*p*W**2
        st['classes']+=1
    poly=[]
    for d in range(r+1):
        U=Counter()
        for c in product(range(p),repeat=d):
            V=[(-1)**d*sum(x*pow(b,i,p) for i,x in enumerate(c+(1,)))%p for b in t]
            if all(V):U[tuple(log[x]%Q for x in V)]+=1
        poly.append(U)
    z=[0]*Q
    for a in product(range(Q),repeat=r):
        if not any(a):continue
        def lift(P):
            h=z[:]
            for u,e in P.items():h[sum(v*w for v,w in zip(a,u))%Q]+=e
            return h
        L=[lift(u) for u in poly]
        assert len(set(L[-1]))==1
        L=L[:-1]+[z]*(N+1)
        # Since Q is prime, a multiple of 1+X+...+X^{Q-1} is zero at zeta_Q.
        S=[None]+[lift(T[n]) for n in range(1,N+1)]
        for n in range(1,N+1):
            w=[-n*i for i in L[n]]
            for d in range(1,n+1):
                for i,u in enumerate(S[d]):
                    for j,v in enumerate(L[n-d]):
                        w[(i+j)%Q]+=u*v
            assert len(set(w))==1
            st['euler checks']+=1
def parameters():
    n=0
    for r in range(1,10):
        for Q in range(2,32):
            W=Q**r
            for h in (16*(r+2),100*(r+2),1000000):
                for q in ((W*h)**2,(W*h+1)**2,(W*h+1)**2+W*h):
                    I=q//(2*W);B=isqrt(q)//W;m=B*W-4*W*(r+2)
                    assert W*(I+r)<q
                    assert m*(I+B-1)+(r-1)*m*(m-1)//2<I*B*W
                    assert (I-1+q*(B+r))*W<=m*(q+16*(r+3)*isqrt(q)*W)
                    assert m>=isqrt(q)//2
                    n+=1
    print('dimension',n)

def norm_test():
    # Check the base identity for adjoining radicals and the Hasse factors.
    st=Counter()
    for p in (3,5,7,11,13):
        for n in (1,2,3,4):
            q=p**n;H=(q-1)//2
            for r in (1,2):
                W=2**r;I=q//(2*W)
                if W*(I+r)>=q:continue
                # At rational F_p-valued X, Z=X^q holds as used in the proof.
                for X in range(r,p):
                    for t in range(r):
                        assert pow((X-t)**2,H,p)*(X-t)%p==(pow(X,q,p)-t)%p
                if q<=140:
                    # Verify independence after specialization of Z=X^q to a rational
                    # value by a nonzero minor. All entries are in the prime field.
                    best=0
                    for Z in range(p):
                        base={}
                        for a in product(range(2),repeat=r):
                            for i in range(I):
                                u=[0]*i+[1]
                                for j,w in enumerate(a):
                                    for k in range(H*w):
                                        u=[(x-j*y)%p for x,y in zip([0]+u,u+[0])]
                                v=[0]*q
                                for j,t in enumerate(u):v[j%q]=(v[j%q]+t*pow(Z,j//q,p))%p
                                for j in range(q):
                                    if not v[j]:continue
                                    if j not in base:
                                        base[j]=v;break
                                    w=base[j]
                                    v=[(x*w[j]-y*v[j])%p for x,y in zip(v,w)]
                        best=max(best,len(base))
                        if best==I*W:break
                    assert best==I*W,(p,q,r,best,I*W)
                    st['rank']+=1
                # Hasse derivative term for a single shifted factor incl. order >= p.
                if q>500:continue
                b=1
                for l in range(min(H+1,12)):
                    for j in range(min(q,2*p+1)):
                        assert comb(q*b+l,j)%p==comb(l,j)%p
                        st['hasse']+=1
    print(st)
if __name__=='__main__':
    assert __debug__
    parameters();norm_test()
    st=Counter()
    for p,Q,t,n in ((3,2,(0,1),5),(5,2,(0,1,3),4),(7,3,(0,1,2),4),(11,5,(0,1,3),3),
                    (13,3,(0,1,2,4),3),(29,7,(2,7),2)):
        main_test(p,Q,t,n,st)
    print(st)
