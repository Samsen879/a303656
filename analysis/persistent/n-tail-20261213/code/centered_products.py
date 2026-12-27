#!/usr/bin/env python3
"""Here: python3 -I -B -S code/centered_products.py"""
from collections import Counter,defaultdict
from math import gcd,isqrt,comb,lcm,prod,log,pi,ceil
from itertools import product,permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors
from jet_weights import piv
from quiet_torsion import subgroup

def indices(d):
    return [(k-y,y) for k in range(d+1) for y in range(k+1)]

def vertices(lines,prim):
    D=lcm(*(d for d,a,b in lines))
    P=defaultdict(list)
    for i,(d,a,b) in enumerate(lines):
        for t in range(d):
            if prim and gcd(t,d)>1:continue
            P[(D//d*a*t%D,D//d*b*t%D)].append(i)
    return P,D

def rsum(d,t):
    v=1
    for p,j in fk.factorize(d).items():
        if t%p**(j-1):return 0
        v*=p**(j-1)*((p-1) if t%p**j==0 else -1)
    return v

def parity(L,out):
    P,D=vertices(L,True)
    if (0,0) in P:return
    rows=[]
    while P:
        (u,v),J=next(iter(P.items()))
        g=gcd(D,gcd(u,v));d=D//g
        U=[a for a in range(d) if gcd(a,d)==1]
        for a in U:assert P.pop((a*u%D,a*v%D))==J
        for i,j in indices(len(J)-1):
            for l in range(len(U)):
                rows.append((d,u//g,v//g,i,j,l))
    rows.append((1,0,0,0,0,0))
    rank={};B=[]
    for a,b in indices(8*len(rows)):
        X=sum(((a&i)==i and (b&j)==j and (rsum(d,a*u+b*v+l)&1))<<k for k,(d,u,v,i,j,l) in enumerate(rows))
        while X:
            k=X.bit_length()
            if k not in rank:
                rank[k]=X;B.append((a,b));break
            X^=rank[k]
        if len(rank)==len(rows):break
    assert len(rank)==len(rows)
    P,D=vertices(L,True)
    u2=sum(len(t)**2 for t in P.values())
    R=max(isqrt(u2-1)+1,max(max(sum(len(J) for (x,y),J in P.items() if (x,y)[j]==t) for t in range(D)) for j in [0,1]))
    assert a+b<=8*R+1
    out['mod 2']+=1;out['odd ranks']+=len(rank)
    if len(rows)<=18:
        from quiet_torsion import det
        M=[[comb(a,i)*comb(b,j)*rsum(d,a*u+b*v+l) for a,b in B] for d,u,v,i,j,l in rows[:-1]]
        F=[(-1)**k*det([r[:k]+r[k+1:] for r in M]) if len(piv([r[:k]+r[k+1:] for r in M],1000003))==len(M) else 0 for k in range(len(B))]
        assert all(sum(x*y for x,y in zip(r,F))==0 for r in M)
        assert sum(z*9**x*25**y for z,(x,y) in zip(F,B))%2
        out['odd exact']+=1
        for p in fk.inert_primes(7,200):
            if (p-1)%D:continue
            for d,u,v,i,j,l in rows[:-1]:
                if i or j or l:continue
                w=subgroup(p,d)
                for k in range(d):
                    if gcd(k,d)!=1 or (pow(w,u*k,p),pow(w,v*k,p))!=(9%p,25%p):continue
                    assert sum(z*9**x*25**y for z,(x,y) in zip(F,B))%p==0
                    out['native div']+=1

def ranks():
    out=Counter()
    A=[[(3,1,a) for a in range(t)] for t in [2,3]]
    A+=[[(d,1,i) for i in [1,2,4]] for d in [5,9,15,21]]
    A+=[[(3,1,0),(5,0,1),(9,1,0)],[(5,1,1),(5,1,1),(15,1,4)],[(3,1,1),(5,1,2),(15,5,3)]]
    for p in fk.inert_primes(7,170):
        d=lcm(fk.order(9,p),fk.order(25,p))
        if d>=48:continue
        z=subgroup(p,d)
        a,b=[next(i for i in range(d) if pow(z,i,p)==w%p) for w in [9,25]]
        A.append([(d,a,b),(d,1,0)]);out['native']+=1
    for L in A:
        parity(L,out)
        for prim in [False,True]:
            P,D=vertices(L,prim)
            r=sum(comb(len(t)+1,2) for t in P.values())
            u2=sum(len(t)**2 for t in P.values())
            assert r<=u2
            if not prim:
                assert u2==sum(gcd(gcd(d,e),a*v-b*u) for d,a,b in L for e,u,v in L)
            u=isqrt(u2-1)+1
            for t in range(1,20000):
                p=t*D+1
                if p>200 and fk.factorize(p)=={p:1}:break
            z=subgroup(p,D)
            # An intentionally small cut, followed by a longer one when needed.
            B=indices(2*u+1)
            rows=[[(comb(i,a)*comb(j,b)*pow(z,(i*x+j*y)%D,p))%p for i,j in B]
                  for (x,y),J in P.items() for a,b in indices(len(J)-1)]
            assert len(rows)==r
            if len(piv(rows,p))==r:
                out['jets']+=r
                if len(piv(rows+[[pow(9,i,p)*pow(25,j,p) for i,j in B]],p))==r+1:
                    out['rank+']+=1
                else:out['A mod p undecided']+=1
            else:
                out['small undecided']+=1
                z0=max(u,max(max(sum(len(J) for (x,y),J in P.items() if (x,y)[j]==r0) for r0 in range(D)) for j in [0,1]))
                for g in (2,4,8):
                    B=indices(g*z0+1)
                    rows=[[(comb(i,a)*comb(j,b)*pow(z,(i*x+j*y)%D,p))%p for i,j in B]
                          for (x,y),J in P.items() for a,b in indices(len(J)-1)]
                    if len(piv(rows+[[pow(9,i,p)*pow(25,j,p) for i,j in B]],p))==r+1:
                        out['jets']+=r;out['rank+']+=1;out['broadened']+=1
                        break
                else:raise AssertionError((p,L,prim,r,z0))
            if not prim:
                for x,y in product(range(-5,6),repeat=2):
                    if gcd(x,y)!=1:continue
                    k=sum(gcd(d,x*a+y*b) for d,a,b in L)
                    f=Counter()
                    for (i,j),J in P.items():f[(x*i+y*j)%D]+=len(J)
                    assert f[0]==k==max(f.values())
                    out['binomials']+=1
    print(out)

def add(a,b):
    return tuple(x+y for x,y in zip(a,b))

def poly(n,entries):
    v=Counter()
    for k,y in entries:
        x=[0]*(2*n)
        for i,j in k:x[i]+=j
        v[tuple(x)]+=y
    return {k:y for k,y in v.items() if y}

def muladd(V,A,F,c):
    for i,a in A.items():
        for j,b in F.items():
            k=add(i,j);V[k]=V.get(k,0)+c*a*b
            if not V[k]:del V[k]

def cofactors(M,n):
    # exterior expansion along ordered rows
    w=len(M)+1;dp={0:{(0,)*(2*n):1}}
    for R in M:
        nxt=defaultdict(dict)
        for s,A in dp.items():
            for j,F in enumerate(R):
                if s>>j&1 or not F:continue
                muladd(nxt[s+2**j],A,F,(-1)**((s>>(j+1)).bit_count()))
        dp={i:v for i,v in nxt.items() if v}
    return [{k:(-1)**j*y for k,y in dp.get(2**w-1-2**j,{}).items()} for j in range(w)]

def hom(k,L):
    if k<0:return
    if len(L)==1:
        yield [(L[0],k)]
    else:
        for i in range(k+1):
            for u in hom(k-i,L[1:]):yield [(L[0],i)]+u

def trial(L,prim,out):
    # Pairwise coprime orbit supports outside the origin.
    n=len(L);B=indices(8);M=[]
    for i,(d,a,b) in enumerate(L):
        assert d in [3,5,7]
        for g in range(d-1):
            M.append([poly(n,[([(2*i,x),(2*i+1,y)],int((x*a+y*b)%d==g)-int((x*a+y*b)%d==d-1))]) for x,y in B])
    if not prim:
        for a,b in indices(n-1):
            M.append([poly(n,[(u+v,1) for u in hom(x-a,list(range(0,2*a+1,2))) for v in hom(y-b,list(range(2*n-1,2*n-2*b-2,-2)))]) for x,y in B])
    V=[[sum(F.values()) for F in R] for R in M]+[[9**x*25**y for x,y in B]]
    C=list(piv(V,1000003));assert len(C)==len(V)
    B=[B[i] for i in C]
    M=[[R[i] for i in C] for R in M]
    F=cofactors(M,n)
    norm=sum(sum(abs(y) for y in f.values()) for f in F)
    assert norm<=len(B)*prod(sum(sum(abs(y) for y in f.values()) for f in R) for R in M)
    ev=sum(sum(f.values())*9**x*25**y for f,(x,y) in zip(F,B))
    assert ev
    for R in M:
        test={}
        for f,g in zip(F,R):muladd(test,f,g,1)
        assert not test
    # Coefficients of Z^a multiply Z_i^h: group by h+sum(a); configuration is -a.
    U=defaultdict(Counter)
    for f,(x,y) in zip(F,B):
        for e,c in f.items():
            h=(x+sum(e[::2]),y+sum(e[1::2]))
            U[h][tuple(-v for v in e)]+=c
    good=0;check=0
    for (x,y),u in U.items():
        if not u:continue
        F0=Counter()
        for a,z in u.items():
            b=(x+sum(a[::2]),y+sum(a[1::2]))
            assert b in B;F0[b]+=z
        for i,(d,r,s) in enumerate(L):
            rows=defaultdict(Counter)
            for a,z in u.items():rows[a[:2*i]+a[2*i+2:]][(a[2*i]*r+a[2*i+1]*s)%d]+=z
            assert all(len({t[j] for j in range(d)}| (set() if prim else {0}))==1 for t in rows.values())
        v=sum(9**i*25**j*z for (i,j),z in F0.items())
        check+=v;good+=bool(v)
        if not prim:
            for i,j in indices(n-1):assert not sum(comb(a,i)*comb(b,j)*z for (a,b),z in F0.items())
    assert ev==check and good
    out['pencils']+=1;out['configurations']+=sum(len(f) for f in F)
    out['groups']+=len(U);out['good']+=good;out['largest l1']=max(out['largest l1'],norm)

def lifts():
    out=Counter()
    for t in [2,3]:
        L=[(3,1,j) for j in range(t)]
        for prim in (False,True):
            if not prim and t==3:continue
            trial(L,prim,out)
    for prim in (False,True):trial([(3,1,2),(5,2,3)],prim,out)
    print(out)

def widths():
    S=Counter()
    for d in [3,5,7,9,11,13,15,21,25,27,45,81]:
        for s in range(d):
            B=isqrt(d)+2
            V=[(x,y) for x in range(-B,B+1) for y in range(1,B+1) if (x+s*y)%d==0]
            assert V
            V+= [(-x,-y) for x,y in V]
            if B>=d:V.extend([(-d,0),(d,0)])
            m=min(x*x+y*y for x,y in V)
            # count one vector on each unoriented line
            Q={}
            for x,y in V:
                c=gcd(x,y)*(1 if y>0 or (y==0 and x>0) else -1)
                r=(x//c,y//c)
                Q[r]=min(Q.get(r,10**10),x*x+y*y)
            T=max(Q.values())
            assert sum(r**(-.5) for r in Q.values())<=m**(-.5)+2*pi*T**.5/d
            S['line sums']+=1
            for w in [(2*B+3,i*(2*B+3)+1) for i in range(3)]:
                labels=[w[0]*x+w[1]*y for x,y in V]
                assert len(set(labels))==len(labels)
                S['sorted']+=1
    # Full arrays on different cosets. A random tensor sum has many cancellations.
    from random import Random
    rng=Random(17)
    for n in (2,3,4):
        for _ in range(20):
            V=[]
            for i in range(n):
                d=rng.choice([3,5,9,15])
                V.append([((d*j-i*k),k) for j,k in [(0,0),(0,1),(1,-1),(-1,1)]])
            M=Counter()
            for j in range(4):
                L=[rng.sample(range(4),2) for _ in V]
                for h in product(range(2),repeat=n):
                    M[tuple(L[i][a] for i,a in enumerate(h))]+=(-1)**sum(h)
            M={v:y for v,y in M.items() if y}
            if not M:continue
            for i in range(n):
                T=Counter()
                for v,y in M.items():T[v[:i]+v[i+1:]]+=y
                assert not any(T.values())
            for w in [(1,41),(45,-19),(-12,37)]:
                X=[[x*w[0]+y*w[1] for x,y in P] for P in V]
                if any(len(set(A))!=4 for A in X):continue
                R=[[sorted(A).index(y) for y in A] for A in X]
                ok=False
                for a in product(range(1,4),repeat=n):
                    T=Counter()
                    for v,y in M.items():
                        T[tuple(int(R[i][j]>=a[i]) for i,j in enumerate(v))]+=y
                    if any(T.values()):
                        assert all((-1)**sum(v)*T[v]==T[(0,)*n] for v in product(range(2),repeat=n))
                        ok=True;break
                assert ok
                A=[sum(X[i][j] for i,j in enumerate(v)) for v in M]
                assert max(A)-min(A)>=sum(min(abs(x-y) for x in P for y in P if x!=y) for P in X)
                S['threshold']+=1
    for a in range(9):
        for b in range(7):
            d=3**a*5**b
            m=1
            for i in range(2*d+1):
                if (m-17)%d==0:break
                m=m*2%d
            else:raise AssertionError(d)
            S['Frobenius']+=1
    print(S)
if __name__=='__main__':ranks();lifts();widths()
