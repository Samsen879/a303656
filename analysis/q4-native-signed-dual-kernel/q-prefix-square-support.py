#!/usr/bin/env python3
"""d=65: exact prime-square separation of four original q rows."""
from fractions import Fraction as F
from math import gcd,isqrt
from itertools import product,count
from functools import lru_cache
from runpy import run_path
from pathlib import Path

base=run_path(str(Path(__file__).with_name('replay.py')))
G,L,root,gate=(base[x] for x in ('G','L','root','gate'))
primes=(7,11)
P0=77
force=P0**3*G
n,m=1,0
for _ in range(107):
    n,m=2*n+3*m,n+2*m
U=(3*n+3*m,n+3*m)
N=U[0]**2+U[1]**2
J=force*((10**60+force-1)//force)
p=J*N
P=p*p+1
assert P%force==1 and gcd(U[1],P0)==1
lo=J**20//(10**8*p*U[0])
r0=-(n*U[0]+m*U[1])*pow(N,-1,P)%P
patterns=list(product((-1,1),repeat=2))


def crt(x,mod,y,p):
    return x+mod*((y-x)*pow(mod,-1,p)%p)


def leg(x,p):
    r=pow(x%p,(p-1)//2,p)
    return -1 if r==p-1 else r


def zero_local(p,A,B):
    # Exact cyclotomic criterion: Phi_(p^2)=1+x^p+...+x^((p-1)p).
    m=p*p
    v=[0]*m
    for u in range(1,m):
        if u%p:
            v[(A*u+B*pow(u,-1,m))%m]+=1
    return all(len(set(v[i::p]))==1 for i in range(p))


def replay(phase,rv,g):
    xmod,mod=rv,G
    for r in primes:
        target=(r*r-m)*pow(U[1],-1,r**3)%r**3
        xmod=crt(xmod,mod,target,r**3)
        mod*=r**3
    assert mod==force
    lam=lo+(r0+P*((xmod-r0)%force)-lo)%(P*force)

    def rows(j):
        ll=lam+j*P*force
        x,y=n+ll*U[0],m+ll*U[1]
        q=P*(x*x+y*y)
        result=[]
        for s in (1,-1):
            a,b=p*x-s*y,p*y+s*x
            u,v=U[0]-s*p*N*x,U[1]-s*p*N*y
            c0,e0=p*u-s*v,p*v+s*u
            assert c0%P==e0%P==0
            c,e=4*c0//P,4*e0//P
            z=9*q+(c*c+e*e)//4-12
            assert gate(a,b,c,phase) and gcd(a,L)==g and a*e-b*c==4
            assert all(a%r**3==(-s*r*r)%r**3 for r in primes)
            assert (3*a-e//2)**2+(3*b+c//2)**2==z
            assert (3*a+e//2)**2+(3*b-c//2)**2==z+24
            result.append((a,b,c,e,z))
        return q,result

    data=[rows(j) for j in range(4)]
    q0,A0=data[0]
    z0,z1=(r[-1] for r in A0)
    x=root(24*q0,3)
    X,H=x**3,x*x
    assert 0<z1-z0<H and 13**2000<=X<17**2000
    T=root(X**19,20)
    qL,qR,qC=q0-3*T//10**5,q0-T//10**5,q0-2*T//10**5
    X19=X**19
    scale=1<<(4*X.bit_length())
    guard=L*root(X,6)

    @lru_cache(None)
    def rad(q,Y):
        D=Y-9*q+12-F(4,q)
        assert 2**20*X19<(100*D)**20<6**20*X19
        value=4*D/q
        w=isqrt(value.numerator*scale*scale//value.denominator)
        return D,F(w,scale),F(w+1,scale)

    def slopes(a,b,Y):
        q=a*a+b*b
        D,lo,hi=rad(q,Y)
        N=4*a*b*((9-F(4,q*q))/q+D/(q*q))
        return N/hi,N/lo,abs(F(4,q)-F(8*b*b,q*q))

    a=A0[0][0]
    s0=slopes(a,isqrt(qC-a*a),F(z0))[0].__floor__()
    K0=root(X,5)
    ks=[next(k for k in count(3*K0//4)
             if tuple(leg(L*k,r) for r in primes)==sigma)
        for sigma in patterns]
    assert all(X<(2*k)**5<32*X for k in ks)
    delta=F(8*p*N,P)

    for j,(q,R) in enumerate(data):
        assert X<32*q<=2*X and qR<q
        for t,k in enumerate(ks):
            h=L*k
            for i,(a,b,c,e,z) in enumerate(R):
                sign=-1 if i==0 else 1
                res,step=0,1
                for r,sc in zip(primes,patterns[j]):
                    want=next(u for u in range(1,r) if leg(-sign*32*u,r)==sc)
                    res=crt(res,step,want,r)
                    step*=r
                n0=h*s0//32
                ell=next(sign*32*(res+step*u) for u in count((n0-res+step-1)//step)
                         if gcd(res+step*u,a//g)==1)
                assert gcd(ell,a)==g and ell%32==0 and abs(ell)<a*L//2
                flags=[]
                for r in primes:
                    mod=r*r
                    unit=pow(a*L//mod,-1,mod)
                    flags.append(zero_local(r,unit*ell,-4*unit*h))
                assert (not any(flags))==(j==t)
                ends=((z0-H,(1,0)),(z1-H,(0,1)),(z0,(-1,0)),(z1,(0,-1)),
                      (F(z0)-F(1,3),(0,0)))
                for Z,atoms in ends:
                    assert X<=3*Z and Z+H<=X
                    assert tuple(int(z==Z+H)-int(z==Z) for *_,z in R)==(
                        atoms if j==0 else (0,0))
                    _,lo0,hi0=rad(q,F(Z))
                    _,lo1,hi1=rad(q,F(Z+H))
                    assert lo1>hi0 and 100*k*max(abs(lo0+lo1-delta),
                                                abs(hi0+hi1-delta))<1
                    bl,br=isqrt(qL-a*a),isqrt(qR-a*a)
                    assert X<32*(a*a+bl*bl)<32*(a*a+br*br)<32*q
                    for Y in (F(Z),F(Z+H)):
                        _,hi,gl=slopes(a,bl,Y)
                        low,_,gr=slopes(a,br,Y)
                        assert abs(ell)-h*(hi+gl)>guard
                        assert h*(low-gr)-abs(ell)>guard
    print(phase,'four actual q patterns; 7^2 and 11^2 local gates, originally admitted angles and endpoints pass')


if __name__=='__main__':
    for phase,rv,g in ((73,57,2),(181,3,4)):
        replay(phase,rv,g)

