#!/usr/bin/env python3
"""Here: python3 -I -B -S code/jet_weights.py"""
from collections import Counter, defaultdict
from itertools import product
from math import comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from many_shifts import choose, col

def piv(V,p):
    B={}
    for z in V:
        v=[x%p for x in z]
        for i,x in enumerate(v):
            if not x:continue
            if i not in B:
                inv=pow(x,-1,p);B[i]=[t*inv%p for t in v]
                break
            v[:]=[(t-x*u)%p for t,u in zip(v,B[i])]
    return B
def annihilator(V,N,p):
    B=piv(V,p)
    for j in range(N):
        if j in B:continue
        v=[0]*N;v[j]=1
        for i in sorted(B,reverse=True):
            v[i]=-sum(t*u for t,u in zip(B[i],v))%p
        yield v

def jets(c,E,Y,x,m,p,sign,A,reverse):
    V=[]
    for e in E:
        ve=col(c,x,[sign*u for u in e],1,m,p)
        V.append([(t*pow(ve[0],-1,p))%p for t in ve])
    for l in range(m):
        for y in Y:
            if reverse:
                yield [y[n]*V[n][l]*pow(x,i,p)%p for n in range(len(E)) for i in range(A+1)]
            else:
                yield [y[n]*sum(comb(i,j)*pow(x,i-j,p)*V[n][l-j]
                               for j in range(min(i,l)+1))%p for n in range(len(E)) for i in range(A+1)]

def ranks():
    C=Counter()
    for h in [2,3,4]:
        for p in [101,179]:
            c=[0,1,3,4][:h]
            E=[tuple((2+i)*v for i,v in enumerate(e)) for e in product(range(3),repeat=h) if sum(e)<=3]
            for Y in [[[1]*len(E)],[[1]*len(E),[sum(e) for e in E]],[[1+i*i for i in range(len(E))]]]:
                for m in [3,5]:
                    A=3;B=A+(h-1)*(m-1)
                    for t in range(1,m+1):
                        r=[len(piv(jets(c,E,Y,x,t,p,-1,0,True),p)) for x in range(5,10)]
                        # At ordinary x, rank increments need not be decreasing.
                        G=max(r)
                        if t==1:seq=[0]
                        seq.append(G)
                    assert all(2*seq[j]>=seq[j-1]+seq[j+1] for j in range(1,m))
                    C["growth"]+=1
                    def allrows(sign,r,A,rev):
                        for x in range(5,B+6):
                            yield from jets(c,E,Y,x,r,p,sign,A,rev)
                    rev=piv(allrows(-1,m,A,True),p)
                    fwd=piv(allrows(1,m,A,False),p)
                    assert len(piv([*rev.values(),*fwd.values()],p))==len(fwd)==len(rev)
                    C['row spaces']+=1
                    for s in range(1,m+1):
                        W=len(piv(allrows(-1,s,0,True),p))
                        assert len(fwd)*s<=(B+1)*m*W
                        C['bounds']+=1
                        if h==2:
                            V=[[y[n]*choose(-e[0],i)*choose(-e[1],j) for n,e in enumerate(E)]
                               for y in Y for i in range(s) for j in range(s-i)]
                            assert len(piv(V,p))==W
                            for a in set(e[0] for e in E):
                                U=[[y[n]*(e[0]==a)*pow(e[1],i,p) for n,e in enumerate(E)]
                                   for y in Y for i in range(s-3)]
                                assert len(piv(V+U,p))==W
                                if U:C["split"]+=1
    print(C)

def check(p,H,f,d,s,m,A):
    C=Counter()
    E=list(product(range(d+1),range(3)))
    Y=[[1]*len(E)]
    M=[(a*H,b*f) for a,b in E]
    W=[[pow(a,i,p)*pow(b,j,p)%p for a,b in E] for i in range(s) for j in range(s-i)]
    cls=defaultdict(list)
    for x in range(2,p):cls[pow(1-x,H,p),pow(x,f,p)].append(x)
    (u,v),T=max(cls.items(),key=lambda z:len(z[1]))
    # Force identities at the one fixed pair of group constants.
    def eqns():
        for w in W:
            for k in range(d*H+2*f+A+1):
                yield [w[n]*pow(u,-a,p)*pow(v,-b,p)*comb(a*H,k-i-b*f)*(-1)**(k-i-b*f)%p
                      if k>=i+b*f else 0 for n,(a,b) in enumerate(E) for i in range(A+1)]
    RR=list(annihilator(eqns(),len(E)*(A+1),p))
    C["kernels"]+=1;C["dim"]+=len(RR)
    for x in range(2,p):
        if pow(x,f,p)!=v:continue
        D=s if x in T else max(0,s-d)
        if D==0:continue
        for j in range(m):
            # Cleared coefficient of P(X+Z)/P(X) as a polynomial in X.
            Q=[]
            for e,g in M:
                for i in range(A+1):
                    row=[0]*(A+j+1)
                    for k in range(j+1):
                        for z in range(k+1):
                            row[i+j-k+z]+=comb(i+g,k)*comb(e,j-k)*(-1)**(j-k+z)*comb(k,z)
                    Q.append(row)
            for l in range(D):
                vj=[sum(r[t]*comb(t,l)*pow(x,t-l,p) for t in range(l,len(r)))%p for r in Q]
                for h in RR:
                    assert sum(a*b for a,b in zip(vj,h))%p==0
                    C['hit jets' if x in T else 'extra jets']+=1
    return C

def checks():
    C=Counter()
    for p in fk.inert_primes(7,150):
        h,g=fk.periods(p)
        for H,f in ((h,g),(g,h)):
            if max(H,f)>20:continue
            for d,s in [(1,1),(1,2),(2,2),(2,3)]:
                C+=check(p,H,f,d,s,4,max(H,f)*s+2)
    print(C)
    C=Counter()
    for f in (1,3,11,100,10001):
        for m in (3,240,10**10,10**50):
            for d in (1,13,10**4):
                for H in (64*f**3,10**30*f**5):
                    for s in (1,d,2*d):
                        # Arithmetic in the rank and budget comparison
                        if s<=m:
                            assert m*m>=4*H*f*s or 2*f*m<=H*d
                        else:
                            assert 2*f*s<=H*d
                        C['constant checks']+=1
    print(C)

if __name__=='__main__':
    ranks();checks()
