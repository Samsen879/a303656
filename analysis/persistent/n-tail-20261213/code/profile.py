#!/usr/bin/env python3
"""Replay: python3 -I -B code/profile.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,isqrt,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
from torus_barrier import phi

C=2**32

def radius(L,p):
    ell=(2*L-1).bit_length()
    return isqrt(L*ell**p-1)+1

def inv(n,p):
    low=0
    high=n*n
    while high>low+1:
        mid=(high+low)//2
        if radius(mid,p)>=n:high=mid
        else:low=mid
    assert radius(high,p)>=n and (high==1 or radius(low,p)<n)
    return high

def profiles():
    tests=0
    for p in [0,1,2]:
        bsum=asum=bsq=F(0)
        total=F(0)
        for j in range(9,90):
            K=1<<j
            gt=inv(K,p)
            for q in [3,5]:
                R=inv(8*K,p)
                L=1
                while L<R:L*=q
                assert R<=L<=q*R and radius(L,p)>=8*K
                assert L.bit_length()<=K//2
            if p==1:assert 8*j*gt>=4**j and gt*j<=2*4**j
            if p==2:assert gt*j*j<=2*4**j
            a=min(F(1),F(inv(K//8,p)-inv(K//16,p),K*K))
            asum+=a
            b=a/(1+asum)
            bsq+=b*b
            assert bsq<=1-1/(1+asum)
            if b<F(1,K):b=F(0)
            total+=b*K*K
            assert total<=inv(K//8,p)
            bsum+=b
            tests+=1
    print("inverse scales, increments, projections",tests)

def endpoints():
    assert (F(8)*(F(2,C)+F(10,isqrt(C))))<F(1,100)
    assert 16*(F(169*9*12,C)+F(8,3**64))<F(1,100)
    assert (F(8,7)**8<3)
    assert F(1,15)-F(1,240)==F(1,16)
    assert F(1,1-F(578,1000))*F(1,1-F(448,1000))<5
    assert 3*578**2>10**6 and 5*448**2>10**6
    for k in range(512,1601):
        D=3**k
        assert D >= (2*C*k**3)**2
        assert 2*D//(2*C*k**3)>=isqrt(D)+1
        assert 3**(4*k)>5**(2*k+1)
        assert 90*240<=k**6 and k**40<=3**k
        assert 2**(k.bit_length()-1)<=k
        for a in [1,k//2,k-1]:
            d=3**a*5**(k-a)
            low=d//(C*k**3)
            assert low*low>=d
            assert 1+2*d*(2*low-1)<3**(4*k)
    for k in range(32,2000):
        assert (5*k**3)**2<3**k
    print("endpoint checks",1089*3,1968)

def relations():
    # Small analogue of the exclusion step, using a reduced cutoff to
    # make exclusion non-vacuous at enumerable values.
    n=total=bad=0
    for D in [75,135,225,375,675,1125,1875,2025,3375]:
        for N in [D//3,D//2,D-1]:
            A=set()
            for t in divisors(D):
                if t<=32:continue
                R=isqrt(isqrt((t-1)//32))
                badt=set()
                for a in range(-R,R+1):
                    for b in range(-R,R+1):
                        w=max(max(a,0)+max(b,0),max(-a,0)+max(-b,0))
                        if gcd(a,b)!=1 or 32*w**4>=t:continue
                        matches={s for s in range(1,N+1) if (a+b*s)%t==0}
                        assert len(matches)<=N//t+1
                        if matches:assert gcd(b,t)==1
                        badt|=matches
                assert len(badt)<=9*R**2*(N//t+1)
                A|=badt
            kept=[s for s in range(1,N+1,15) if s not in A]
            total+=len(kept)
            bad+=len(A)
            for L in [1,3,5,7,9,15,25,45,D]:
                g=gcd(D,L);d=D//g
                c=Counter(s%d for s in kept)
                assert sum(u*u for u in c.values())<=N*F(N+d,d)
                for a in range(-5,6):
                    for b in range(-5,6):
                        if gcd(a,b)!=1:continue
                        w=max(max(a,0)+max(b,0),max(-a,0)+max(-b,0))
                        count=Counter(d//gcd(d,a+b*s) for s in kept)
                        for e,u in count.items():
                            t=d//e
                            assert t<=32*w**4 and u<=N//t+1
                n+=1
    print("reduced-cutoff sets, excluded (before 1 mod 15), retained",n,bad,total)

def actual():
    points=[]
    for p in fk.inert_primes(7,500000):
        D=lcm(*fk.periods(p))
        if set(fac(D))<={3,5}:
            points.append((p,D))
    n=groups=0
    for L in [1,2,3,5,7,9,15,25,27,45,81,225,625]:
        weights=Counter()
        for p,D in points:
            x=pow(9,L,p);y=pow(25,L,p)
            d=D//gcd(D,L)
            assert pow(x,d,p)==pow(y,d,p)==1
            # Pick a generator by prime powers and read the two exponents.
            z=1
            for q,a in fac(d).items():
                w=x if pow(x,d//q,p)!=1 else y
                z=z*pow(w,d//q**a,p)%p
            vals={pow(z,t,p):t for t in range(d)}
            assert len(vals)==d
            u,v=vals[x],vals[y]
            assert gcd(u,v,d)==1
            # Normalize each local primitive pair by its first unit coordinate.
            a=b=0
            for q,k in fac(d).items():
                t=q**k
                scale=pow(u if u%q else v,-1,t)
                j=(d//t)*pow(d//t,-1,t)
                a+=u*scale*j;b+=v*scale*j
            a%=d;b%=d
            assert gcd(a,b,d)==1 and (a*v-b*u)%d==0
            for i,j in [(0,1),(1,0),(-2,3),(1,-1),(7,-2),(b,-a)]:
                e=d//gcd(d,i*a+j*b)
                val=pow(x,i,p)*pow(y,j,p)%p
                assert pow(val,e,p)==1 and all(pow(val,e//q,p)!=1 for q in fac(e))
            weights[d,a,b]+=(p-1).bit_length()
            n+=1
        groups+=len(weights)
        z=sum(F(v*v,phi(key[0])) for key,v in weights.items())
        v=sum(weights.values())
        assert v*v<=z*sum(phi(key[0]) for key in weights)
    print("real p, powers, projected orbits",len(points),n,groups)

if __name__=="__main__":
    assert __debug__
    profiles();endpoints();relations();actual()
