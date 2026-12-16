# python3 -I -B -S code/filtered_taylor.py
"""Integral Taylor correction for one residue at a time, including moved centres."""
from collections import Counter
from math import gcd,lcm,comb,prod,log
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac
rd=Random(906)
cnt=Counter()
def inds(n):
    return [(i,r-i) for r in range(n) for i in range(r+1)]
def mul(a,b,n,m):
    h={}
    for (i,j),u in a.items():
        for (r,t),v in b.items():
            if i+r+j+t>=n: continue
            idx=(i+r,j+t)
            h[idx]=(h.get(idx,0)+u*v)%m
    return {q:x for q,x in h.items() if x}
def power(f,l,n,m):
    a={(0,0):1}
    while l:
        if l&1:a=mul(a,f,n,m)
        l//=2
        if l:f=mul(f,f,n,m)
    return a
def shift(f,x,y,n,m):
    h={}
    for i,j in inds(n):
        t=sum(a*comb(r,i)*comb(s,j)*pow(x,r-i,m)*pow(y,s-j,m)
              for (r,s),a in f.items() if r>=i and s>=j)%m
        if t:h[(i,j)]=t
    return h
def divide(f,g,n,m):
    inv=pow(g[0,0],-1,m)
    h={}
    for i,j in inds(n):
        h[i,j]=inv*(f.get((i,j),0)-mul(h,g,n,m).get((i,j),0))%m
    assert mul(h,g,n,m)=={k:v for k,v in f.items() if v}
    return h
def test_correction():
    # Local calculations on a randomly moved genuine torsion pair and a
    # synthetic thick residue. G agrees through order e at the centre.
    for p in fk.inert_primes(7,4500):
        d=lcm(*fk.periods(p))
        if max(fac(d))>5:continue
        for n in range(1,8):
            for e in [1,2,4]:
                q=p**e;m=q**n
                theta=tuple(pow(a,p**(n*e),m) for a in (9,25))
                assert all(pow(x,d,m)==1 and (x-a)%p==0 for x,a in zip(theta,(9,25)))
                h=rd.randrange(1,d)
                z=tuple((pow(x,h,m)+q*rd.randrange(m))%m for x in theta)
                # Any integral selector with a unit value is enough locally.
                base={key:rd.randrange(m) for key in inds(5)}
                while shift(base,*z,1,p)=={}:
                    base[0,0]+=1
                g=power(shift(base,*z,n,m),n,n,m)
                target={k:rd.randrange(m) for k in inds(n)}
                local=divide(target,g,n,m)
                polys=shift(local,-z[0],-z[1],n,m)
                out=mul(g,shift(polys,*z,n,m),n,m)
                assert out=={k:v for k,v in target.items() if v}
                cnt["lifts"]+=1
                for u in [1,2,3]:
                    a,b=rd.randrange(m)*q,rd.randrange(m)*q
                    delta=tuple((z[i]+t)%m for i,t in enumerate((a,b)))
                    T=mul(power(shift(base,*delta,n,m),n,n,m),shift(polys,*delta,n,m),n,m)
                    want=shift(target,a,b,n,m)
                    # A second selector is zero only modulo q, not modulo q^n.
                    other={k:rd.randrange(m) for k in inds(n)}
                    other[0,0]=q*rd.randrange(1,p)
                    bad=mul(power(other,n,n,m),shift(polys,*delta,n,m),n,m)
                    for i,j in inds(n):
                        div=q**(n-i-j)
                        assert (T.get((i,j),0)-want.get((i,j),0))%div==0
                        assert bad.get((i,j),0)%div==0
                        cnt['filtered']+=1
                        cnt['partial']+=bool(bad.get((i,j),0)%m)
def staircase():
    for n in range(1,33):
        for c in [1,6,35,14641]:
            b=[sum(comb(2*n-1,k)*comb(2*n-1-k,j-k)*(-1)**(j-k)*c**(2*n-1-j)
                   for k in range(n,j+1)) for j in range(2*n)]
            for r in range(n):
                assert b[r]==0
                assert sum(v*comb(j,r)*c**(j-r) for j,v in enumerate(b) if j>=r)==(c**(2*n-1) if r==0 else 0)
            cnt['step']+=1
def gradients():
    # Compute true e, a Teichmueller lift and the kernel lattice by its index.
    det=1
    for p in fk.inert_primes(7,200000):
        d=lcm(*fk.periods(p))
        if max(fac(d))>5: continue
        q=p
        while all(pow(a,d,p*q)==1 for a in [9,25]):q*=p
        v=[((pow(a,d,q*q)-1)//q)%q for a in [9,25]]
        delta=[((pow(a,q*q,q*q)-a)//q)%q for a in [9,25]]
        assert all((d*x+a*y)%q==0 for x,a,y in zip(delta,[9,25],v))
        i=next(i for i,u in enumerate(delta) if gcd(q,u)==1)
        r=(-delta[1-i]*pow(delta[i],-1,q))%q
        for j in range(15):
            x=[0,0]
            x[1-i]=rd.randrange(-q,q)
            x[i]=rd.randrange(-q,q) if j%3==1 else r*x[1-i]+q*rd.randrange(-q,q)
            assert ((x[i]-r*x[1-i])%q==0)==(sum(k*l for k,l in zip(x,delta))%q==0)
            cnt["directions"]+=1
        det*=q
        cnt["places"]+=1
    cnt["index_bits"]=det.bit_length()
def bounds():
    for K in [1e8,1.2e8,1e10,1e14,1e19]:
        r=6*(33*log(2)+20*log(K)+.002*K)
        assert r<.0121*K
        assert 18*r+log(30)+4*log(8e8)<.3*K-1
        assert 100*log(K)+.9235*K+3*r<.961*K
        assert 64*r<.78*K and 30*r<.4*K
        assert 60*r+log(1000)<.74*K
        assert (.5-.998)*K+log(100*K)<0
        cnt['bounds']+=1
test_correction()
staircase()
gradients()
bounds()
print(cnt)
