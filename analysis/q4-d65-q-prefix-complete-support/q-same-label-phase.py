#!/usr/bin/env python3
"""Exact same-label local phase and geometry controls, fixed d=65."""
from fractions import Fraction as F
from itertools import count,product
from math import gcd,isqrt
from pathlib import Path

primes=(7,11)
M=32*77**2
L=864*65


def crt(x,m,y,n):
    return x+m*((y-x)*pow(m,-1,n)%n)


def distance(x):
    return abs(x-round(x))


def check_local(r,a,ell,h,root):
    p=r*r
    u=pow(a*L//p,-1,p)
    terms=[0]*p
    for x in range(1,p):
        if x%r:
            terms[(u*(ell*x-4*h*pow(x,-1,p)))%p]+=1
    for s in (1,-1):
        terms[(s*2*u*root)%p]-=r
    # Exact equality of sums of p^2-th roots, using Phi_(p^2).
    assert all(len(set(terms[v::r]))==1 for v in range(r))


def test_same_label(phase,rows,X,H,z0,z1,qL,qR,s0,rad,slopes,guard,k,delta,n,m):
    h=L*k
    approximation=F(M*m,L*n)
    modulus=approximation.denominator
    inverse=pow(approximation.numerator,-1,modulus)
    assert X<(2*k)**5<32*X
    phases=(z0-H,z1-H,z0,z1,F(z0)-F(1,3))

    def residue(a,which,mode):
        ans,step=0,32
        for r in primes:
            mod=r*r
            if mode=='locked':
                u=pow(a*L//mod,-1,mod)
                tau=-pow(4*u*u*h,-1,mod)
            else:
                tau=-(1 if which==0 else 4)*pow(4*h,-1,mod)
            ans=crt(ans,step,tau,mod)
            step*=mod
        assert step==M
        return ans

    def first_rep(a,which,mode):
        base=(-1 if which==0 else 1)*h*s0
        return base+(residue(a,which,mode)-base)%M

    def safe(a,ell):
        return gcd(a,ell)**20<X  # stronger than the original full gcd cutoff

    data={j:rows(j) for j in (0,1,2,3,76)}
    for r in primes:
        u=[]
        for j in (0,1):
            u.append([pow(a*L//(r*r),-1,r*r) for a,*_ in data[j][1]])
        assert all((u[1][i]-u[0][i])%r==0 for i in (0,1))
        nu=[(u[1][i]-u[0][i])//r%r for i in (0,1)]
        assert nu[0] and nu[1]==-nu[0]%r
        assert all((s*2*nu[0]+t*4*nu[1])%r for s,t in product((1,-1),repeat=2))
        for j in range(77):
            for i,(a,*_) in enumerate(rows(j)[1]):
                assert pow(a*L//(r*r),-1,r*r)==(u[0][i]+j*r*nu[i])%(r*r)

    for j,(q,R) in data.items():
        assert X<32*q<=2*X and qR<q
        (ap,bp,*_),(am,bm,*_)=R
        sp,sm=F(bp,ap),F(bm,am)
        gamma=4*(sp-sm)/q
        u0,v0=rad(q,F(z0))[1:]
        u1,v1=rad(q,F(z0+H))[1:]
        middle=(u0+v0+u1+v1)/2
        em=next(first_rep(am,1,'locked')+M*t for t in count()
                if safe(am,first_rep(am,1,'locked')+M*t))
        for t in count():
            ell0=first_rep(ap,0,'locked')+M*modulus*t
            start=k*(middle+gamma)-ell0*sp/L+em*sm/L
            jstep=round(modulus*start)*inverse%modulus
            ep=ell0+M*jstep
            if safe(ap,ep):
                break

        moving=[next(first_rep(a,i,'moving')+M*t for t in count()
                     if safe(a,first_rep(a,i,'moving')+M*t))
                for i,(a,*_) in enumerate(R)]
        for i,((a,b,c,e,z),ell,drift) in enumerate(zip(R,(ep,em),moving)):
            for r in primes:
                mod=r*r
                u=pow(a*L//mod,-1,mod)
                assert -4*h*ell*u*u%mod==1
                check_local(r,a,ell,h,pow(u,-1,mod))
                check_local(r,a,drift,h,1+i)
            for l in (ell,drift):
                assert l%32==0 and safe(a,l) and abs(l)<a*L//2
            bl,br=isqrt(qL-a*a),isqrt(qR-a*a)
            assert X<32*(a*a+bl*bl)<32*(a*a+br*br)<32*q
            for Z in phases:
                for Y in (F(Z),F(Z+H)):
                    _,hi,gl=slopes(a,bl,Y)
                    low,_,gr=slopes(a,br,Y)
                    assert min(abs(ell),abs(drift))-h*(hi+gl)>guard
                    assert h*(low-gr)-max(abs(ell),abs(drift))>guard

        for Z in phases:
            o0,p0=rad(q,F(Z))[1:]
            o1,p1=rad(q,F(Z+H))[1:]
            assert o1>p0 and 100*k*max(abs(o0+o1-delta),abs(p0+p1-delta))<1
            left=k*(o0+o1+gamma)-ep*sp/L+em*sm/L
            right=k*(p0+p1+gamma)-ep*sp/L+em*sm/L
            assert round(left)==round(right)
            assert max(distance(left),distance(right))*n<10**9
            assert X<=3*Z and Z+H<=X
            signs=tuple(int(z==Z+H)-int(z==Z) for *_,z in R)
            expected={(z0-H):(1,0),(z1-H):(0,1),z0:(-1,0),z1:(0,-1)}
            assert signs==(expected.get(Z,(0,0)) if j==0 else (0,0))
    print(phase,'same label: local drift and exact lock, original angle and endpoint controls passed')


if __name__=='__main__':
    parent=Path(__file__).with_name('q-prefix-square-support.py').resolve()
    source=parent.read_text()
    marker='    delta=F(8*p*N,P)'
    assert source.count(marker)==1
    injection=marker+(
        '\n    test_same_label(phase,rows,X,H,z0,z1,qL,qR,s0,rad,slopes,guard,ks[0],delta,n,m)\n'
        '    return'
    )
    # The parent is a read-only seed source; no replay is overwritten.
    exec(compile(source.replace(marker,injection),str(parent),'exec'),
         {'__name__':'__main__','__file__':str(parent),'test_same_label':test_same_label})

