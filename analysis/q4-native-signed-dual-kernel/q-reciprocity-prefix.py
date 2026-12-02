#!/usr/bin/env python3
"""Exact native controls for reciprocal completion of the hard q prefix."""
from fractions import Fraction as F
from math import gcd, isqrt
from itertools import count
from pathlib import Path
from collections import Counter

L=864*65
rs=(7,11)
eta=1  # a nonzero original mod-77 twist


def crt(x,m,y,n):
    return x+m*((y-x)*pow(m,-1,n)%n)


def reciprocal(a0,h,l,x,m,M):
    # Returns the smooth part and the two rational modular phases.
    left=F(l*x*pow(M,-1,m)-4*h*pow(M*x,-1,m),m)
    smooth=F(l*x,M*m)-F(4*h,M*x*m)
    small=F((4*h*pow(x,-1,M)-l*x)*pow(m,-1,M),M)
    large=F(4*h*pow(M,-1,x)*pow(m,-1,x),x)
    assert (left-smooth-small-large).denominator==1
    return smooth


def tiny_energy_control(r,A):
    # Exact correlation after taking the Fourier transform of |Kl|^2.
    for d in (1,2,r-1):
        lhs=Counter((A*(pow(t,-1,r)-pow((t+d)%r,-1,r)))%r
                    for t in range(1,r) if (t+d)%r)
        inv=A*pow(d,-1,r)%r
        rhs=Counter(inv*(z+pow(z,-1,r)-2)%r for z in range(2,r))
        assert lhs==rhs


def check_q(phase,g,rows,X,H,z0,z1,qL,qR,s0,rad,slopes,guard,root,delta):
    D0=g*77**2
    M=D0*L
    data=[rows(j) for j in (0,1,2,3,M)]
    mm=[[T[0]//D0 for T in A] for _,A in data]
    assert all(gcd(v,M)==1 for row in mm for v in row)
    assert all((mm[-1][i]-mm[0][i])%M==0 for i in (0,1))
    assert all(gcd(mm[1][i]-mm[0][i],mm[0][i])==1 for i in (0,1))
    k=next(g*t for t in count(3*root(X,5)//(4*g)) if gcd(g*t,77)==1)
    h=L*k
    assert X<(2*k)**5<32*X and h%(g*L)==0
    angles=[]
    for i in (0,1):
        aphase=(1 if i else -1)*h*s0
        v,W=0,g*L
        for r in rs:
            p=r*r
            v=crt(v,W,-pow(4*h,-1,p),p)
            W*=p
        assert W==M
        ell=next(v+M*t for t in count((aphase-v+M-1)//M)
                 if all(gcd(A[i][0],v+M*t)**20<X for _,A in data))
        assert ell%(g*L)==0 and all((-4*h*ell-1)%(r*r)==0 for r in rs)
        angles.append(ell)

    primes=[p for p in range(101,400) if all(p%d for d in range(2,isqrt(p)+1))]
    residues=[]
    for i in (0,1):
        r=next(p for p in primes
               if p not in residues and gcd(p,M*h*(mm[1][i]-mm[0][i]))==1
               and all(gcd(p,a[i])==1 for a in mm))
        residues.append(r)
        tiny_energy_control(r,4*h*pow(M,-1,r)%r)
    ref={}
    ends=((z0-H,(1,0)),(z1-H,(0,1)),(z0,(-1,0)),(z1,(0,-1)),(F(z0)-F(1,3),(0,0)))
    for j,((q,A),row_m) in enumerate(zip(data,mm)):
        assert X<32*q<=2*X and qR<q
        geom=F(4*k,q)*(F(A[0][1],A[0][0])-F(A[1][1],A[1][0]))
        for i,((a,b,*_),ell,x,m) in enumerate(zip(A,angles,residues,row_m)):
            assert 0<x<m and ell%32==0 and abs(ell)<a*L//2
            shift=reciprocal(a,h,ell,x,m,M)-F(ell*b,a*L)
            geom+=shift if i==0 else -shift
            bl,br=isqrt(qL-a*a),isqrt(qR-a*a)
            assert X<32*(a*a+bl*bl)<32*(a*a+br*br)<32*q
            for Z,_ in ends:
                for Y in (F(Z),F(Z+H)):
                    _,hi,gl=slopes(a,bl,Y)
                    lo,_,gr=slopes(a,br,Y)
                    assert abs(ell)-h*(hi+gl)>guard
                    assert h*(lo-gr)-abs(ell)>guard
        for Z,atoms in ends:
            assert X<=3*Z and Z+H<=X
            assert tuple(int(z==Z+H)-int(z==Z) for *_,z in A)==(
                atoms if j==0 else (0,0))
            _,l0,u0=rad(q,F(Z)); _,l1,u1=rad(q,F(Z+H))
            assert l1>u0 and 100*k*(u1-l0)<1
            assert 100*k*max(abs(l0+l1-delta),abs(u0+u1-delta))<1
            tlo,thi=geom+k*(l0+l1),geom+k*(u0+u1)
            if j==0:
                ref[Z]=(tlo,thi)
            lo,hi=ref[Z]
            assert max(abs(tlo-hi),abs(thi-lo))<F(1,100)
    assert M%77==0 and eta%77!=0
    print(phase,'nonzero mod-77 twist, two reciprocal kernels, hard q and literal ends passed')


if __name__=='__main__':
    parent=Path(__file__).with_name('q-prefix-square-support.py').resolve()
    src=parent.read_text()
    marker='    delta=F(8*p*N,P)'
    inject=marker+(
        '\n    check_q(phase,g,rows,X,H,z0,z1,qL,qR,s0,rad,slopes,guard,root,delta)\n'
        '    return'
    )
    assert src.count(marker)==1
    exec(compile(src.replace(marker,inject),str(parent),'exec'),
         {'__name__':'__main__','__file__':str(parent),'check_q':check_q})

