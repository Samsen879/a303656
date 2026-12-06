#!/usr/bin/env python3
"""Independent native norm branches, annular weights and shared pivot."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cached_property
from itertools import combinations
from math import ceil, floor, gcd, isqrt, prod

X,H=2**98304,2**65536
p,q=37,41
D=p*q
GRID=2**200


def crt(residues,moduli):
    total=prod(moduli)
    return sum(a*(total//r)*pow(total//r,-1,r) for a,r in zip(residues,moduli))%total


def log12(x):
    assert 1<=x<=2
    z=(x-1)/(x+1)
    l=F(floor(z*GRID),GRID)
    u=F(ceil(z*GRID),GRID)
    lo=hi=F(0)
    for j in range(110):
        lo+=F(floor(2*l*GRID/(2*j+1)),GRID)
        hi+=F(ceil(2*u*GRID/(2*j+1)),GRID)
        l=F(floor(l*z*z*GRID),GRID)
        u=F(ceil(u*z*z*GRID),GRID)
    return lo,hi+2*u/(221*(1-z*z))


def sqrt_lo(x):
    return F(isqrt(floor(x*GRID**2)),GRID)


def parameters():
    a,b=log12(F(2))
    Llo,Lhi=1+98304*a,1+98304*b
    Glo=16*a+log12((Llo-1)/65536)[0]
    Ghi=16*b+log12((Lhi-1)/65536)[1]
    logLlo=16*a+log12(Llo/65536)[0]
    logLhi=16*b+log12(Lhi/65536)[1]
    j0=floor(sqrt_lo(Llo)/(1+logLhi))
    j1=floor((sqrt_lo(Lhi)+F(1,GRID))/(1+logLlo))
    assert j0==j1==21 and 2**j0>2*Lhi
    nlo=F(X,256*H*2**j0)*Glo
    nhi=F(X,256*H*2**j0)*Ghi
    return j0,Glo,Ghi,nlo,nhi


@dataclass(frozen=True)
class Row:
    s:int
    t:int
    c:int
    b:int

    @cached_property
    def A(self):
        return self.s*self.s+self.t*self.t

    @cached_property
    def x(self):
        return F(self.s*self.c+self.t*self.b,self.A)

    @cached_property
    def a0(self):
        return self.A+F(36,self.A)-12

    def m(self,j):
        return self.A+(self.c+self.s*j)**2+(self.b+self.t*j)**2-12

    def m_mod(self,j,r):
        s,t,c,b=(self.s%r,self.t%r,self.c%r,self.b%r)
        return (s*s+t*t+(c+s*j)**2+(b+t*j)**2-12)%r

    def gate(self,j,r):
        m=self.m_mod(j,r)
        return m*(m+24)%r==0

    def disk(self,j,Y):
        return self.A*(self.x+j)**2<=Y-self.a0

    def check(self,j,phase,offsets):
        s,t,c,b=self.s,self.t,self.c,self.b
        assert s%2 and t%2==c%2==b%2==0
        assert s*b-t*c==6 and gcd(s,t)==1
        m=self.m(j)
        assert m%216==phase and all((m+a)%r==0 for a,r in zip(offsets,(p,q)))
        C,B=c+j*s,b+j*t
        assert (s-B)**2+(t+C)**2==m
        assert (s+B)**2+(t-C)**2==m+24
        assert F(X,3)<m-H<m<X
        assert int(self.disk(j,m))-int(self.disk(j,m-H))==1
        assert int(self.disk(j,m+H))-int(self.disk(j,m))==0


def affine(z):
    return Row(11+216*z,8+216*z,2,2)


def small(phase,offsets,params):
    J,Glo,Ghi,_,_=params
    target=ceil(32*2**J/Glo)
    for j in range(target,target+325):
        if affine(0).m_mod(j,216)!=phase:
            continue
        local=[next((z for z in range(r) if (affine(z).m(j)+a)%r==0),None)
               for r,a in zip((p,q),offsets)]
        if None not in local:
            break
    else:
        raise AssertionError("small norm CRT construction failed")
    z0=crt(local,(p,q))
    target_s=4*isqrt(X)//(9*j)
    z=(target_s-11)//216
    row=affine(z-(z-z0)%D)
    row.check(j,phase,offsets)
    return row,j


def from_bottom(k,c):
    b=4*c+6
    return Row(k*c+1,k*b+4,c,b)


def large(phase,offsets,params):
    J=params[0]
    # Make t divisible by p^2, and t a unit mod the other marked prime.
    cp=next(c for c in range(p) if (4*c+6)%p and
            (from_bottom((-4*pow(4*c+6,-1,p))%p,c).m(0)+offsets[0])%p==0)
    cq=next(c for c in range(q) if (from_bottom(0,c).m(0)+offsets[1])%q==0)
    ca=next(c for c in range(0,216,2) if from_bottom(0,c).m(0)%216==phase)
    moduli=(216,p*p,q)
    step=prod(moduli)
    k=crt((0,-4*pow(4*cp+6,-1,p*p)%(p*p),0),moduli)
    k+=ceil(F(8*2**J-k,step))*step
    c0=crt((ca,cp,cq),moduli)
    c=isqrt(X//34)//k
    row=from_bottom(k,c-(c-c0)%step)
    row.check(0,phase,offsets)
    assert row.t%p**2==0 and gcd(row.t,D)==p
    return row,0


def scale_U(S2):
    return 1<<(isqrt(floor(S2)).bit_length()-1)


def plateau(row,Z,params):
    _,g0,g1,nlo,nhi=params
    for i in (0,1):
        R=Z+i*H-row.a0
        assert 16*g0*g0*row.A*R > (2*nhi*H)**2
    k=ceil(F(3,2)*nhi*D)
    while gcd(k,D)!=1:
        k+=1
    xi=F(k,D)
    assert nhi<xi<2*nlo and all(gcd(int(108*D*sign*xi),D)==1 for sign in (-1,1))


def branch(row,j,phase,is_large,params):
    m=row.m(j)
    Z=m-F(2,7)
    R=Z-row.a0
    S2=row.A*R
    U=scale_U(S2)
    assert row.a0<=Z-H and row.disk(j,Z+H) and not row.disk(j,Z)
    assert S2==row.A*(Z+12-row.A)-36 and U*U<=S2<4*U*U
    if is_large:
        assert 2*row.A>Z+12 and row.A>F(X,3)
        assert R/row.A<F(1,2**20) and R/row.A<36*F(U*U,X*X)
    else:
        assert 2*row.A<Z+12 and F(X,3)<R<X
        assert F(U*U,X)<row.A<16*F(U*U,X)
        assert R/row.A>10**10 and R/row.A < 4*F(X*X,U*U)
    plateau(row,Z,params)
    print("native phase, branch, shift, dyadic log2 U",phase,"large" if is_large else "small",j,U.bit_length()-1)


def shared_inverse_control(row,phase):
    Q,u,zstar,t0=row.t,row.s,row.b%q,row.c%p
    # Pivot t: Q*companion-u*z=-6.
    modulus=p*Q
    invE=pow(q,-1,modulus)
    d=invE*(Q*t0+6)%modulus
    e=-invE*zstar%modulus
    residue=(d*pow(u,-1,modulus)+e)%modulus
    assert gcd(d,modulus)==gcd(Q,6)
    hit=(row.b-zstar)//q
    assert (row.b-zstar)%q==0 and (hit-residue)%modulus==0
    miss=next(108*q*j for j in range(1,p) if not row.gate(108*q*j,p))
    false=((row.b+Q*miss)-zstar)//q
    assert row.m_mod(miss,216)==phase and row.gate(miss,q) and not row.gate(miss,p)
    assert (false-residue)%Q==0 and (false-residue)%modulus!=0
    # At this fixed pivot an exact annulus can restrict u to two singleton intervals.
    lo,hi=row.A-u,row.A+u
    floor_pos=isqrt(hi-Q*Q)
    ceil_pos=isqrt(lo-Q*Q-1)+1
    assert (floor_pos,ceil_pos)==(u,u)
    assert all(lo<=Q*Q+s*s<=hi for s in (-u,u))
    print("shared square-pivot false gate, phase and shift",phase,miss)


def below_constant_late(row,phase,params):
    # True LOWER radius is x/6; j=0 is a genuine nearest mark at
    # distance 5x/6, below the fixed c but past U/X.
    Z=row.a0+row.A*row.x*row.x/36
    R=Z-row.a0
    U=scale_U(row.A*R)
    W=5*row.x/6
    F0=row.x/6
    assert F(X,3)<Z<X and row.a0<=Z-H and 2*row.A>Z+12
    assert row.gate(0,D) and row.m_mod(0,216)==phase
    assert F(U,X)<W<F(1,32) and W<54*D
    assert row.m(0)>Z+H
    assert row.m(0)-Z==2*row.A*F0*W+row.A*W*W
    assert row.A*W*W==F(5,2)*(2*row.A*F0*W)
    plateau(row,Z,params)
    print("genuine late mark below fixed c, phase, quadratic/linear",phase,F(5,2))


def annular_control():
    primes=(5,13,17)
    for low,high in ((25,25),(841,917)):
        R=isqrt(high)
        points=[(s,t) for s in range(-R,R+1) for t in range(-R,R+1)
                if low<=s*s+t*t<=high]
        A=[s*s+t*t for s,t in points]
        for g in (1,3):
            n=6//g
            def E(A):
                return A*(g*A-n)*(g*A+n)
            direct=sum(prod(F(r,r-2) for r in primes if E(a)%r==0) for a in A)
            expanded=F(0)
            for size in range(len(primes)+1):
                for factors in combinations(primes,size):
                    expanded+=prod(F(2,r-2) for r in factors)*sum(E(a)%prod(factors)==0 for a in A)
            assert direct==expanded>0
            for r in primes:
                assert max(sum(E(s*s+t*t)%r==0 for t in range(r)) for s in range(r))<=6
            print("annulus, g, point count, direct expanded weight",low,high,g,len(points),direct)


if __name__=="__main__":
    assert H**3==X**2
    # beta=10/98304, so P=X^(beta/2)=32 and v=1024.
    params=parameters()
    annular_control()
    for phase,offsets in ((73,(0,24)),(181,(24,0))):
        s,j=small(phase,offsets,params)
        branch(s,j,phase,False,params)
        r,j=large(phase,offsets,params)
        branch(r,j,phase,True,params)
        shared_inverse_control(r,phase)
        below_constant_late(r,phase,params)
    print("PASS maximum J=21, literal norm branches, annular boundary, shared digit, and late switch")
