# python3 -I -B -S code/fan_fibres.py
"""Tests of exact fibre peeling, projective masks and compaction inequalities."""
from pathlib import Path
from collections import Counter,defaultdict
from math import gcd,isqrt,ceil,sqrt,prod
from itertools import product
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from fan_window import Fan,mul,sub,add,det
C=Counter()
rng=Random(76591)
p=2521

def exp(r,w):return pow(r[0],w[0],p)*pow(r[1],w[1],p)%p
def primitive(d):
    a=next(a for a in range(1,p) if pow(a,d,p)==1 and all(pow(a,t,p)!=1 for t in range(1,d)))
    return [pow(a,t,p) for t in range(d)]

def rank(M):
    D={}
    for v in M:
        v=list(v)
        for i,q in enumerate(v):
            if q%p==0:continue
            if i in D:
                v=[(s-q*t)%p for s,t in zip(v,D[i])]
            else:
                g=pow(q,-1,p)
                D[i]=[s*g%p for s in v]
                break
    return len(D)

def check_chart(F,S,P,d):
    U=F.u[:F.n//2];k=len(S);R=S.copy();spent=0
    mode,v=divmod(P,F.n)
    e=F.u[v]
    off=0
    for w in U:
        if mode==2 or (mode==1 and det(w,e)==0):
            for z in list(R):
                if exp(z,w)==exp((7,13),w):
                    off+=1;R.remove(z)
    C['separately handled']+=off
    for w in U:
        A=defaultdict(list)
        for Z in R:A[exp(Z,w)].append(Z)
        for a,L in A.items():
            t=max(map(abs,w))
            if len(L)**2<=k*t**2:continue
            spent+=t
            R.difference_update(L)
            left=F.v[v]
            q=w if not F.bad(1,add(left,w)) else mul(-1,w)
            assert not F.bad(1,add(left,q))
            if mode==1 and det(q,e)==0 or mode==2:
                assert a!=exp((7,13),w)
            C['rich factors']+=1
    assert spent**2<=k
    # On the residual points the low-direction counts have the required bound.
    for w in U:
        a=Counter(exp(t,w) for t in R)
        assert max(a.values(),default=0)**2<=k*max(map(abs,w))**2
    R=list(R)
    zeta=R+([(7,13)] if mode==2 else [])
    if zeta:
        for n in range(1,len(zeta)+1):
            cols=[(i,j) for i in range(n+1) for j in range(n+1-i)]
            M=[[exp(s,t) for t in cols] for s in zeta]
            if rank(M)==len(zeta):break
        assert n<=1000*(sqrt(k)+k/F.b) and rank(M)==len(zeta)
        C['rank']+=1
        size=1+ceil(100*n/F.b**3)
        assert all(not F.bad(size-1,x) for x in cols)
        if mode!=2:
            # Distinguish the vertex/edge column from the entire interior block.
            M0=[r+[exp(s,mul(size,F.v[v]))] for r,s in zip(M,zeta)]
            assert rank(M0+[[0]*len(cols)+[1]])==len(R)+1
            C['boundary']+=1
    C['groups']+=1

def orbit(F,d,a,b):
    # shortest relation and a reduced second direction
    assert gcd(gcd(a,b),d)==1
    def rel(w):return (w[0]*a+w[1]*b)%d==0
    for i in range(1,d+1):
        z=next((w for w in product(range(-i,i+1),repeat=2) if max(map(abs,w))==i and rel(w)),None)
        if z is not None:break
    w=next(w for w in product(range(-d,d+1),repeat=2) if det(z,w)==d and rel(w))
    t=round((w[0]*z[0]+w[1]*z[1])/(z[0]**2+z[1]**2));w=sub(w,mul(t,z))
    assert sum(map(abs,z+w))*i<=16*d and i**2<=d
    m=1+ceil(3200*d/(i*F.b**3))
    v=mul(m,rng.choice(F.v));goal=mul(-1,v)
    r=round(det(goal,w)/d);s=round(det(z,goal)/d)
    a1=add(mul(r,z),mul(s,w))
    assert rel(a1) and a1!=(0,0) and not F.bad(m-1,add(a1,v))
    C['orbit corners']+=1

def layers():
    for u in [3,5,9]:
        for _ in range(100):
            B=rng.randrange(1,15)
            L=[[rng.randrange(16) for _ in range(rng.randrange(1,u*u+1))] for j in range(B)]
            a=[rng.randrange(15) for j in range(B)]
            Z=sum(sum(l) for l in L);Y=sum(max(l) for l in L)
            H=sum(sum(l)*x for l,x in zip(L,a))
            G=sum(max(l)*x*u for l,x in zip(L,a))
            c=t=0
            for j,l in enumerate(L):
                for n in range(1,max(l)+1):
                    k=sum(v>=n for v in l)
                    c+=sqrt(k);t+=sqrt(k)*a[j]
            assert c*c<=Z*Y+1e-7 and t*t<=H*G/u+1e-6
            C['Cauchy']+=1

if __name__=='__main__':
    for b in [1,2,3,5,7]:
        F=Fan(b)
        for d in [3,5,7,9]:
            z=primitive(d)
            S={(2*x%p,3*y%p) for x,y in product(z,repeat=2)}
            assert (7,13) not in S
            for mode in range(3):
                v=rng.randrange(F.n)
                for M in [S,{(2,3*y%p) for y in z},set(rng.sample(sorted(S),d+1))]:
                    check_chart(F,M,mode*F.n+v,d)
        for d in [3,5,9,15,25,27,45,81,125]:
            for a,b0 in [(1,0),(1,1),(1,7),(3,5)]:
                if gcd(gcd(a,b0),d)==1:orbit(F,d,a,b0)
    layers()
    print(C)
