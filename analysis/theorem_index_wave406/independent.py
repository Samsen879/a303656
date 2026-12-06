#!/usr/bin/env python3
"""Independent exact adverse chord, endpoint activity and distance ledger."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt

X,H=2**1920,2**1280
P,R=1033,1049
D=P*R
GRID=2**920


def down(x):
    return F(floor(x*GRID),GRID)


def up(x):
    return F(ceil(x*GRID),GRID)


def log_atanh(x):
    assert 1<=x<=2
    t=(x-1)/(x+1)
    l,h=down(t),up(t)
    a=b=F(0)
    for j in range(340):
        a+=down(2*l/(2*j+1))
        b+=up(2*h/(2*j+1))
        l,h=down(l*t*t),up(h*t*t)
    return a,b+up(2*h/(681*(1-t*t)))


def scale_parameters():
    l2,h2=log_atanh(F(2))
    loglo,loghi=1920*l2,1920*h2
    g0=10*l2+log_atanh(loglo/1024)[0]
    g1=10*h2+log_atanh(loghi/1024)[1]
    B0,B1=H/g1,H/g0
    L0,L1=1+loglo,1+loghi
    N0,N1=F(X,512*B1*L1),F(X,512*B0*L0)
    assert 7<g0<g1<8 and 1300<L0<L1<1400
    return L0,L1,g0,g1,B0,B1,N0,N1


def root_bounds(x):
    y=F(isqrt(floor(x*GRID**2)),GRID)
    return y,y+F(1,GRID)


@dataclass(frozen=True)
class Native:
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
    return Native(11+216*z,8+216*z)


def native(target,phase,offsets):
    jp=ceil(target)
    for j in sorted(range(jp-108,jp+217),key=lambda j:abs(j-target)):
        if affine(0).m(j)%216!=phase or gcd(j,D)!=1:
            continue
        solutions=[[z for z in range(r) if (affine(z).m(j)+a)%r==0]
                   for r,a in zip((P,R),offsets)]
        if all(solutions):
            break
    else:
        raise AssertionError("no independent native CRT class")
    a,b=[rows[-1] for rows in solutions]
    zclass=(a*R*pow(R,-1,P)+b*P*pow(P,-1,R))%D
    target_top=isqrt(X)//(2*j)
    z=(target_top-11)//216
    row=affine(z-(z-zclass)%D)
    assert row.s-row.t==3 and gcd(row.s,row.t)==1
    m=row.m(j)
    assert m%216==phase and all((m+a)%r==0 for r,a in zip((P,R),offsets))
    c,b=2+j*row.s,2+j*row.t
    assert (row.s-b)**2+(row.t+c)**2==m
    assert (row.s+b)**2+(row.t-c)**2==m+24
    return row,j


def support(row,Y,Blo,Bhi):
    R=Y-row.a0
    assert R>0
    low=root_bounds(row.A/Bhi)[0]+root_bounds(row.A*R)[0]/Bhi
    high=root_bounds(row.A/Blo)[1]+root_bounds(row.A*R)[1]/Blo
    return 20*low,20*high


def half_open(row,j):
    atom=row.m(j)
    assert F(X,3)<atom-H<atom<X
    assert int(row.disk(j,atom))-int(row.disk(j,atom-H))==1
    assert int(row.disk(j,atom+H))-int(row.disk(j,atom))==0
    assert not row.disk(j,atom-F(1,3))


def adverse(phase,offsets,params):
    Llo,Lhi,glo,ghi,Blo,Bhi,Nlo,Nhi=params
    row,j=native(112*Llo/ghi,phase,offsets)
    Z=row.m(j)-F(1,3)
    assert F(X,3)<Z<X and row.a0<=Z-H
    half_open(row,j)
    assert not row.disk(j,Z) and row.disk(j,Z+H)
    roots=[]
    for Y in (Z,Z+H):
        R=Y-row.a0
        roots.append(root_bounds(R/row.A))
        assert support(row,Y,Blo,Bhi)[0]/5 > 2*Nhi
    # The row is in the theorem's guaranteed common plateau.
    assert root_bounds(row.A*(Z-row.a0))[0] > Nhi*H
    slo=sum(l for l,h in roots)
    shi=sum(h for l,h in roots)
    djlo=H/(row.A*shi)
    djhi=H/(row.A*slo)
    first=ceil(F(3,2)*Nhi*D)
    for k0 in range(first,first+D):
        if gcd(k0,D)!=1:
            continue
        xi=F(k0,D)
        a,b=xi*slo,xi*shi
        nearest=floor((a+b)/2+F(1,2))
        if max(abs(a-nearest),abs(b-nearest))<F(1,5):
            break
    else:
        raise AssertionError("no exact sine/cosine adverse control")
    assert Nhi<xi<2*Nlo
    assert all(gcd(int(108*D*sign*xi),D)==1 for sign in (-1,1))
    assert F(1,4)<xi*djlo<xi*djhi<F(3,8)
    # A clipped interval at both cutoffs contains the chosen original mode.
    T=(Nhi+xi)/2
    U=(xi+2*Nlo)/2
    assert Nhi<T<xi<U<2*Nlo
    print("adverse phase, shift, numerator mod D, phase 1e-6 bounds",
          phase,j,k0%D,floor(xi*djlo*10**6),ceil(xi*djhi*10**6))


def edge(phase,offsets,params):
    Llo,Lhi,glo,ghi,Blo,Bhi,Nlo,Nhi=params
    row,j=native(5120*Llo,phase,offsets)
    # Center the support boundary at the midpoint of the two actual endpoints.
    a=root_bounds(row.A*Blo)[0]
    b=root_bounds(row.A*Bhi)[1]
    wlo=F(X,10240*Lhi)-b
    whi=F(X,10240*Llo)-a
    assert 0<wlo<whi
    zlo=row.a0+wlo*wlo/row.A-H//2
    zhi=row.a0+whi*whi/row.A-H//2
    Z=floor((zlo+zhi)/2)+F(1,3)
    assert F(X,3)<Z<X and row.a0<=Z-H
    assert F(X,10**9)<row.s**2*Llo**2<F(X,1000)
    a0,a1=support(row,Z,Blo,Bhi)
    b0,b1=support(row,Z+H,Blo,Bhi)
    assert a0<a1<Nlo<Nhi<b0<b1
    v=floor(Nhi*D)+1
    while gcd(v,D)!=1:
        v+=1
    xi=F(v,D)
    T=(Nhi+xi)/2
    U=(xi+b0)/2
    assert a1<Nlo<Nhi<T<xi<U<b0<2*Nlo
    assert all(gcd(int(108*D*sign*xi),D)==1 for sign in (-1,1))
    upper_radius2=(Z+H-row.a0)/row.A
    assert upper_radius2.denominator%3==0 and upper_radius2.denominator%9!=0
    assert root_bounds(row.A*(Z-row.a0))[1] < Nlo*H
    print("one-endpoint phase, shift, numerator mod D, support gap x 1e9",
          phase,j,v%D,floor((b0-a1)*10**9))


def ledger(params):
    Llo,Lhi,glo,ghi,Blo,Bhi,Nlo,Nhi=params
    threshold=Nhi*H
    first=F(X,512*Lhi*64)
    scales=[first]
    while scales[-1]<2*X:
        scales.append(scales[-1]*2)
    below=[s for s in scales if s<threshold]
    above=[s for s in scales if s>=threshold]
    assert 1<=len(below)<=14 and above
    attenuation=sum(min(F(1),threshold/s) for s in scales)
    assert sum(threshold/s for s in above)<2
    widths=[1/Nhi]
    c=F(2,43)
    while widths[-1]<c:
        widths.append(min(2*widths[-1],c))
    assert c<2*widths[-2]
    linear=sum(s*min(F(1),threshold/s) for s in scales)*len(widths)
    quadratic=sum(widths)*attenuation
    assert linear<=threshold*len(scales)*len(widths)
    assert quadratic<3*c*attenuation
    print("activity-based S groups, lower groups, near rings",len(scales),len(below),len(widths))


if __name__=="__main__":
    assert H**3==X**2 and X==1024**192
    assert all(1024<=r<=2048 and r%4==1 and all(r%d for d in range(2,isqrt(r)+1)) for r in (P,R))
    params=scale_parameters()
    for phase,offsets in ((73,(0,24)),(181,(24,0))):
        adverse(phase,offsets,params)
        edge(phase,offsets,params)
    ledger(params)
    print("PASS adverse original sine difference, one-endpoint clipped support, both signs and both atoms")
