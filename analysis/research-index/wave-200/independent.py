from ast import Assign, Name, literal_eval, parse
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv, path


def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]


def gaussian():
    z=50
    ps=primes(z)
    directions={p:next(r for r in range(1,p) if r*r%p==p-1) for p in ps if p%4==1}
    factors={}
    def fac(n):
        out={}
        p=2
        while p*p<=n:
            while n%p==0:
                n//=p
                out[p]=out.get(p,0)+1
            p+=1
        if n>1: out[n]=1
        return out
    reps=Counter()
    for u in range(1,z+1):
        for v in range(z+1):
            if u*u+v*v<=z*z and all((u-r*v)%p for p,r in directions.items()):
                reps[u*u+v*v]+=1
    bins=Counter()
    for m in range(1,z*z+1):
        factors=fac(m)
        mark=sum(e for p,e in factors.items() if p>z and p%4==1)
        bit=all(e%2==0 for p,e in factors.items() if p%4==3)
        assert mark<=1 and reps[m]==bit*2**mark
        if bit: bins[mark]+=1
    # Every same/other mark combination has exact Boolean mass.
    A0=AS=AT=AST=plain=0
    for (i,a),(j,b) in product(bins.items(),repeat=2):
        w=a*b*2**(i+j)
        A0+=w
        AS+=i*w
        AT+=j*w
        AST+=i*j*w
        plain+=a*b
    assert A0-F(AS+AT,2)+F(AST,4)==plain
    # All explicit floor comparisons hold using only rational bounds.
    assert F(3,8)*F(5,9)*F(13,25)>F(1,10)
    cap=F(1000*43,8*42*1512**2)
    assert 85000*cap<F(24,5) and 10000*cap<F(56,100)
    assert F(1,11**2)+F(1,11)<F(1,10)
    print("2500 unit-orbit counts, marked inclusion-exclusion and exact rational floors")


def height():
    data={}
    for node in parse(Path("sources/1885/check.py").read_text()).body:
        if isinstance(node,Assign) and isinstance(node.targets[0],Name):
            key=node.targets[0].id
            if key in ("E","S","BASE"):
                data[key]=literal_eval(node.value)
    E,S,(x,z)=(data[k] for k in ("E","S","BASE"))
    def matpower(n,m):
        def mul(a,b):
            return tuple(sum(a[i+k]*b[2*k+j] for k in range(2))%m
                         for i in (0,2) for j in (0,1))
        g=(x,250*z,z,x)
        a=(1,0,0,1)
        for bit in bin(n)[2:]:
            a=mul(a,a)
            if bit=="1": a=mul(a,g)
        return a[0],a[2]
    p=213247
    ms=(7**4,23**4,2,p**3)
    rs=(31,5028,0,(p*p-E)*pow(S,-1,p**3)%p**3)
    M=prod(ms)
    t=sum(a*(M//m)*pow(M//m,-1,m) for a,m in zip(rs,ms))%M
    assert (t,M)==(8784575327176108268279124,13031136386507535077855486)
    pn=primes(isqrt(p))
    assert all(p%q for q in pn)
    for q,u in ((7,1),(23,8)):
        assert q%4==3 and all(pow(a,(q-1)//2,q)==q-1 for a in (5,10))
        assert matpower(S*M,q**6)==(1,0)
        assert matpower(E+S*t,q**6)==(1,u*q**5)
    assert matpower(S*M,p**4)==(p**4-1,0)
    assert matpower(E+S*t,p**4)[0]==53794*p**3
    a,b=56,325
    A,B,C=17600*b*b+2*a*b,a*(2*b-a),356*a*b
    f=(C-A-B)%p
    assert f==99472 and pow(10,(p-1)//2,p)==pow(f,(p-1)//2,p)==p-1
    assert pow(f*pow(10,-1,p),(p-1)//2,p)==1
    # Uniform coefficient bounds after eliminating the other Pell
    # coordinate, normalized by b^4 s^4.
    assert 18316+500*17604<2**24 and 5*17604<2**18
    assert 18316*2**24+10*2**36<2**49
    assert 250*17604*2**24+10*2**36<2**49
    assert 8192*256==2**21 and 8192**4>2**49
    print("independent frozen CRT and Pell prime powers; both residue orientations and integer bounds")


def cyclotomic():
    path.insert(0,"sources/1949")
    with redirect_stdout(StringIO()):
        source=run_path("sources/1949/cyclotomic.py")
    path.pop(0)
    c=source["c"]
    m=source["m"]
    G,J,JX,t=c.G,c.J,source["JX"],c.t
    def det(rows,p):
        rows=[[z%p for z in row] for row in rows]
        D=1
        for j in range(len(rows)):
            i=next((i for i in range(j,len(rows)) if rows[i][j]),None)
            if i is None:return 0
            if i!=j:
                rows[i],rows[j]=rows[j],rows[i]
                D=-D
            u=rows[j][j]
            D=D*u%p
            for r in range(j+1,len(rows)):
                s=rows[r][j]*pow(u,-1,p)%p
                for k in range(j,len(rows)):
                    rows[r][k]=(rows[r][k]-s*rows[j][k])%p
        return D
    def norm(u,f,p):
        n=len(f)-1
        cols=[c.remainder([0]*k+u,f,p) for k in range(n)]
        return det([v+[0]*(n-len(v)) for v in cols],p)
    def leg(u,f,p):
        d=norm(u,f,p)
        return pow(d,(p-1)//2,p)
    def word(u,p):
        f=m.factors[p]
        w=0
        for j,b in enumerate(f):
            if not c.remainder(u,b,p):
                u=source["quotient"](u,b,p)
                w^=m.expect[p][1][j]
        return w^sum((leg(u,b,p)==p-1)<<j for j,b in enumerate(f))

    for p in (29,37):
        a=-m.F[0]%p
        jpol=[J[6-i]*pow(a,6-i,p)%p for i in range(7)]
        tau=0
        for j,f in enumerate(m.factors[p]):
            if not c.remainder(jpol,f,p):
                tau^=m.expect[p][1][j]
        infinity=word([0,1],p)
        assert infinity==m.expect[p][0]
        print("rank-one words",p,infinity,infinity^tau)
        if p==37: assert infinity^tau==516
        rows={}
        rows[0]=word([-a*pow(-t,-1,p)%p,1],p)
        for k in range(1,p):
            u=[-k]+[0]*6+[1]
            if p==29:
                if any(pow(x,7,p)==k for x in range(1,p)):
                    vals=[source["h"](p,x) for x in range(1,p) if pow(x,7,p)==k]
                    assert len(vals)==7 and sum(pow(v,14,p)==28 for v in vals)>=3
                    continue
                fs=[u]
            else:
                r=next(x for x in range(1,p) if pow(x,7,p)==k)
                h=[-r%p,1]
                fs=[h]+[[v*pow(r,3-i,p)%p for i,v in enumerate(g)]
                         for g in source["cubics"]]
            chars=[leg(source["curve_value"](v,p),v,p) for v in fs]
            if all(w in (0,1) for w in chars):
                z=[(c.comb(7,i)*t**i*a**(7-i)-(k if i==7 else 0))%p for i in range(8)]
                z=c.trim(z,p)
                rows[k]=word(z,p)  # scalar powers have no effect on resultant character of monic u only
            if k==124%p:
                assert all(w==1 for w in chars)
        # Compare monic Kummer representatives, so recompute unnormalized
        # words' possible common scalar with the supplied table explicitly.
        assert rows.keys()==source["rows"][p].keys()
        for k in rows:
            if k==0: continue
            d=(t**7-k)%p
            if d==0: continue
            a0=-m.F[0]%p
            u=[(c.comb(7,i)*t**i*a0**(7-i)-(k if i==7 else 0))*pow(d,-1,p)%p for i in range(8)]
            assert word(u,p)==source["rows"][p][k]

    witnesses={}
    for k in source["ks"]:
        f=[-k]+[0]*6+[1]
        for p in primes(997):
            z=(pow(t,7,p)-k)*(pow(G[0],7,p)+pow(k,20,p)*pow(k-1,7,p))%p
            v=z*norm([j%p for j in JX],f,p)%p
            if p>2 and pow(v,(p-1)//2,p)==p-1:
                witnesses[k]=p
                break
        assert k in witnesses,k
    print("22 nonsquare norm witnesses via modular determinants",sorted(witnesses.items()))


def barrier():
    a=F(3,4)
    for s in (-1,1):
        p=F(1,2)*sum((1+a*z)*(1+s*a*z) for z in (-1,1))
        assert p==1+s*F(9,16)
        for bit in (False,True):
            q=F(1,7)
            law=lambda z:q*(1+s*a*z) if bit else 1-q*(1+s*a*z)
            assert sum(law(z) for z in (-1,1))/2==(q if bit else 1-q)
    assert F(25,16)<F(157,100) and F(42,43)*F(44,43)**2==F(81312,79507)
    print("synthetic one-family law and signed pair factors, exact nonroot normalization")


{"1950":gaussian,"1948":height,"1949":cyclotomic,"1947":barrier}[argv[1]]()
