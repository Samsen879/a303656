# python3 -I -B -S code/fan_window.py
"""Unimodular vertex charts, missing facets and exact section ranks."""
from collections import Counter,defaultdict
from itertools import combinations,product
from math import atan2,gcd
from random import Random
C=Counter()
rng=Random(49176)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def mul(a,x):return a*x[0],a*x[1]
def det(x,y):return x[0]*y[1]-x[1]*y[0]

class Fan:
    def __init__(self,b):
        self.b=b
        self.u=u=sorted(((x,y) for x,y in product(range(-b,b+1),repeat=2)
                           if gcd(x,y)==1),key=lambda x:atan2(x[1],x[0]))
        self.n=len(u);m=self.n//2
        self.v=v=[]
        w=(-sum(x[0] for x in u[:m]),-sum(x[1] for x in u[:m]))
        for t in u:
            v.append(w);w=add(w,mul(2,t))
        assert w==v[0]
        self.r=max(x[0] for x in v)
        assert self.r<=10*b**3
        for i in range(self.n):
            assert det(u[i-1],u[i])==1
            assert det(u[i],v[i])<0
            assert (-det(u[i],v[i]))*100>=b**3*sum(map(abs,u[i]))
            C['unimodular']+=1
    def bad(self,m,x):
        return {i for i,t in enumerate(self.u) if det(t,sub(x,mul(m,self.v[i])))<0}
    def pts(self,m):
        return set(x for x in product(range(-self.r*m,self.r*m+1),repeat=2) if not self.bad(m,x))
    def root(self,t,i,x):
        u=self.u
        s=sub(x,mul(t,self.v[i]))
        return det(s,mul(-1,u[i-1])),det(u[i],s)

def geom():
    for b in range(1,22):
        F=Fan(b);n=F.n
        for i in range(n):
            a=F.u[i];e=mul(-1,F.u[i-1])
            for k in (-2,-1,0,1,2):
                assert F.root(1,i,add(F.v[i],mul(k,a)))==(k,0)
                assert F.root(1,i,add(F.v[i],mul(k,e)))==(0,k)
                C['dual']+=2
        for _ in range(60):
            m=rng.randrange(6);x=tuple(rng.randrange(-9*F.r,9*F.r+1) for k in range(2))
            S=F.bad(m,x)
            assert len(S)<n and sum((i+1)%n not in S for i in S)==int(bool(S))
            C['paths']+=1
            i=rng.randrange(n);v=F.v[i]
            a=F.u[rng.randrange(n)]
            assert not F.bad(1,add(v,a)) or not F.bad(1,sub(v,a))
            C['inward directions']+=1
            for size in (1,2,3):
                J=rng.sample(range(n),size)
                if size==2 and rng.randrange(2):J=[i,(i+1)%n]
                allowed=not any(set(J)<={l,(l+1)%n} for l in S)
                l=sum(map(abs,x))+100*F.r**2
                y=x
                for k in J:y=add(y,mul(l,F.v[k]))
                assert allowed==(not F.bad(m+l*size,y))
                C['localized exponents']+=1

def rank(rows,p=1009):
    basis={}
    for row in rows:
        r={j:c%p for j,c in row.items() if c%p}
        while r:
            j=min(r)
            if j not in basis:
                h=pow(r[j],-1,p)
                basis[j]={k:v*h%p for k,v in r.items()}
                break
            c=r[j]
            for k,v in basis[j].items():
                b=(r.get(k,0)-c*v)%p
                if b:r[k]=b
                elif k in r:del r[k]
    return len(basis)
def complex_check():
    for b in [1,2]:
        n=Fan(b).n
        for L in ([0,1,n//2,n-1] if b==1 else [1,n//2,n-1]):
            forbid={j for i in range(L) for j in [(i,),(i+1,),(i,i+1)]}
            old=int(L==0)
            for r in range(1,4):
                cols=[s for s in combinations(range(n),r) if s not in forbid]
                pos={s:i for i,s in enumerate(cols)}
                def row(t):
                    return {pos[t[:k]+t[k+1:]]:(-1)**k for k in range(r+1)
                            if t[:k]+t[k+1:] in pos}
                new=rank(row(t) for t in combinations(range(n),r+1) if t not in forbid)
                assert old+new==len(cols)
                old=new;C['cochains']+=1

def section(U,constants,p):
    A={(0,0):1}
    for a,c in zip(U,constants):
        B=defaultdict(int)
        for x,v in A.items():
            B[add(x,a)]+=v;B[sub(x,a)]-=v*c
        A={k:v%p for k,v in B.items() if v%p}
    return A
def graded():
    F=Fan(1);U=F.u[:4];p=1009
    V=[F.pts(k) for k in range(6)]
    for i in range(1,5):
        assert {add(x,y) for x in V[1] for y in V[i]}==V[i+1]
    A=section(U,[1,2,3,4],p)
    B=section(U,[6,7,8,9],p)
    H=section(U,[1,7,6,5],p)
    assert all(v in A and v in B for v in F.v)
    for R in [[A,B],[A,B,H],[A,{k:v for k,v in B.items() if k!=F.v[0]}],
              [{k:v for k,v in a.items() if k!=F.v[0]} for a in (A,B)],
              [{k:v for k,v in a.items() if k!=F.v[0]} for a in (A,B,H)]]:
        dims=[]
        for m in range(1,5):
            pos={a:i for i,a in enumerate(sorted(V[m]))}
            def rows():
                for P in R:
                    for t in sorted(V[m-1]):
                        yield {pos[add(k,t)]:v for k,v in P.items()}
            dims.append(len(pos)-rank(rows(),p))
            C['section ranks']+=1
        assert len(set(dims[len(R)-1:]))==1
        if len(R)==2:
            assert dims[-1]==sum(det(F.v[i-1],F.v[i]) for i in range(F.n))
        print('quotients',dims)

if __name__=='__main__':
    geom();complex_check();graded();print(C)
