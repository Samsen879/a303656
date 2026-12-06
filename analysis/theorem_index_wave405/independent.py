#!/usr/bin/env python3
"""Independent exact moving-radius and literal clipped-band checks."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, isqrt, ceil, floor

X,H=2**960,2**640
p,q=53,61
D=p*q
K=600
BITS=480
GRID=1<<BITS


def down(x):
    return F(floor(x*GRID),GRID)


def up(x):
    return F(ceil(x*GRID),GRID)


def log_enclosure(x):
    """Directed atanh series on [1,2], with a geometric remainder."""
    assert 1<=x<=2
    t=(x-1)/(x+1)
    lo,hi=down(t),up(t)
    low=high=F(0)
    for j in range(180):
        low+=down(2*lo/(2*j+1))
        high+=up(2*hi/(2*j+1))
        lo=down(lo*t*t)
        hi=up(hi*t*t)
    return low,high+up(2*hi/(361*(1-t*t)))


def smoothing():
    a,b=log_enclosure(F(2))
    Llo,Lhi=1+960*a,1+960*b
    xlo,xhi=960*a/512,960*b/512
    ulo,uhi=log_enclosure(xlo)[0],log_enclosure(xhi)[1]
    blo,bhi=9*a+ulo,9*b+uhi
    assert 6<blo<bhi<7 and K<Llo<Lhi<700
    return Llo,Lhi,F(H,bhi),F(H,blo)


def sqrt_enclosure(v):
    low=F(isqrt(floor(v*GRID*GRID)),GRID)
    return low,low+F(1,GRID)


@dataclass(frozen=True)
class Row:
    s: int
    t: int

    @property
    def A(self):
        return self.s*self.s+self.t*self.t

    @property
    def x(self):
        return F(2*(self.s+self.t),self.A)

    @property
    def a0(self):
        return self.A+F(36,self.A)-12

    def m(self,j):
        return self.A+(2+j*self.s)**2+(2+j*self.t)**2-12

    def disk(self,j,Y):
        return self.A*(self.x+j)**2<=Y-self.a0


def affine(z):
    return Row(11+216*z,8+216*z)


def native_row(phase,op,oq):
    for j in range(K-50,K+110):
        if affine(0).m(j)%216!=phase:
            continue
        lp=[z for z in range(p) if (affine(z).m(j)+op)%p==0]
        lq=[z for z in range(q) if (affine(z).m(j)+oq)%q==0]
        if lp and lq:
            break
    else:
        raise AssertionError("no genuine native prime assignment")
    z0=next(z for z in range(D) if z%p==lp[-1] and z%q==lq[-1])
    s0=3*isqrt(X)//(7*j)
    z=(s0-11)//216
    row=affine(z-(z-z0)%D)
    assert row.s-row.t==3 and gcd(row.s,row.t)==1
    return row,j


def support(row,Y,Blo,Bhi):
    R=Y-row.a0
    assert R>0
    low=sqrt_enclosure(row.A/Bhi)[0]+sqrt_enclosure(row.A*R)[0]/Bhi
    high=sqrt_enclosure(row.A/Blo)[1]+sqrt_enclosure(row.A*R)[1]/Blo
    return 20*low,20*high


def ceil_eta(v,mod):
    n=ceil(v*mod)
    while gcd(n,mod)!=1:
        n+=1
    return F(n,mod)


def clipped_distances(N,c,end):
    w=1/N
    while w<c:
        w*=2
    far=[w]
    while far[-1]<end:
        far.append(min(2*far[-1],end))
    assert far[-1]==end and far[-1]<2*far[-2]
    weights=sum(1/d for d in far)
    assert weights < 3/c
    return len(far),floor(1000000*weights)


def moving_and_edge(phase,op,oq):
    Llo,Lhi,Blo,Bhi=smoothing()
    row,j=native_row(phase,op,oq)
    m=row.m(j)
    assert ((m+op)%p,(m+oq)%q,m%216)==(0,0,phase)
    c,b=2+j*row.s,2+j*row.t
    assert (row.s-b)**2+(row.t+c)**2==m
    assert (row.s+b)**2+(row.t-c)**2==m+24
    assert m==row.a0+row.A*(row.x+j)**2
    Z=m-F(1,3)
    assert F(X,3)<Z<X and row.a0<=Z-H
    pos=row.x+j
    assert F(K,2)<pos<2*K and F(X,10)<row.s**2*Llo**2<X
    assert row.disk(j,Z+H) and not row.disk(j,Z)
    assert int(row.disk(j,m))-int(row.disk(j,m-H))==1
    assert int(row.disk(j,m+H))-int(row.disk(j,m))==0

    Nlo,Nhi=F(X,256*K*Bhi),F(X,256*K*Blo)
    xi=ceil_eta(F(9,8)*Nhi,D)
    assert Nhi<=xi<2*Nlo and (108*D*xi).denominator==1
    assert gcd(int(108*D*xi),D)==1 and Nlo>F(X,256*Bhi*Llo)
    for Y in (Z,Z+H):
        sq=(Y-row.a0)/row.A
        assert (pos-F(1,16))**2<sq<(pos+F(1,16))**2
        assert support(row,Y,Blo,Bhi)[0]/5>2*Nhi  # 4 lambda
    # Bracket both true cutoffs. Clip a band of width <T and keep
    # some original coprime-grid modes active at the upper endpoint only.
    a0,a1=support(row,Z,Blo,Bhi)
    b0,b1=support(row,Z+H,Blo,Bhi)
    edge_gap=b0-a1
    assert 0<b1-b0<edge_gap/1000 and edge_gap>F(1,50)
    T=a1+edge_gap/4
    U=ceil_eta(b1+edge_gap/4,D)
    edge=ceil_eta(T,D)
    assert a1<T<=edge<b0<b1<U<2*T and T>Nhi
    assert U!=edge and (U*D).denominator==1
    assert int(edge*D)%p and int(edge*D)%q
    # Upper disk transform is genuinely nonzero at rational edge:
    # the squared radius has 3-adic valuation -1.
    sq=(Z+H-row.a0)/row.A
    assert sq.denominator%3==0 and sq.denominator%9!=0 and sq.numerator%3!=0

    # An independent clipped geometric-sum witness.
    band_starts=[]
    right=T*F(145,9)
    a=T
    while a<right:
        band_starts.append(a)
        a*=2
    assert band_starts[-1]<right<2*band_starts[-1]
    assert T*sum(1/a for a in band_starts)==F(31,16)<2
    dist=clipped_distances((Nlo+Nhi)/2,F(3,80),54*D)
    print("phase",phase,"shift",j,"floor(1000 cutoff gap)",floor(1000*edge_gap),
          "edge numerator mod D",int(edge*D)%D,"distance ledger",dist)


if __name__=="__main__":
    assert H**3==X**2 and X==32**192 and 32<=p<q<=64
    moving_and_edge(73,0,24)
    moving_and_edge(181,24,0)
    print("PASS directed log bounds, growing radius, one-active endpoint, clipped bands and physical atoms")
