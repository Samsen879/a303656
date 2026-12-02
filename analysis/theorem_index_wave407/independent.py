#!/usr/bin/env python3
"""Independent #3049 join, native thresholds, exact geometric costs."""
from dataclasses import dataclass
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt

X,H=2**1920,2**1280
p,q=1061,1093
D=p*q
GRID=2**920


def down(x):
    return F(floor(x*GRID),GRID)


def up(x):
    return F(ceil(x*GRID),GRID)


def logarithm_between_1_and_2(x):
    assert 1<=x<=2
    t=(x-1)/(x+1)
    low,high=down(t),up(t)
    a=b=F(0)
    for j in range(340):
        a+=down(2*low/(2*j+1))
        b+=up(2*high/(2*j+1))
        low,high=down(low*t*t),up(high*t*t)
    return a,b+up(2*high/(681*(1-t*t)))


def square_root(x):
    lo=F(isqrt(floor(x*GRID*GRID)),GRID)
    return lo,lo+F(1,GRID)


def times(k,box):
    return tuple(k*x for x in box)


def parameters():
    a,b=logarithm_between_1_and_2(F(2))
    L=(1+1920*a,1+1920*b)
    G=(10*a+logarithm_between_1_and_2((L[0]-1)/1024)[0],
       10*b+logarithm_between_1_and_2((L[1]-1)/1024)[1])
    logL=(10*a+logarithm_between_1_and_2(L[0]/1024)[0],
          10*b+logarithm_between_1_and_2(L[1]/1024)[1])
    scale=X//H
    base=times(F(scale,256),G)
    T=(base[0]/L[1],base[1]/L[0])
    old=(T[0]*square_root(logL[0])[0],T[1]*square_root(logL[1])[1])
    return L,G,base,T,old


def precise_ceil(period,box):
    lo,hi=times(period,box)
    assert ceil(lo)==ceil(hi) and lo%1 and hi%1
    return ceil(lo)


def sections(a,b):
    starts=[]
    while a<b:
        starts.append(a)
        a=min(2*a,b)
    return starts


def actual_join(params):
    L,G,base,T,old=params
    bottom=times(F(1,2),T)
    middle=times(2,T)
    assert middle[1]<old[0]<old[1]<4*T[0]<base[0]
    j=0
    boxes=[]
    while 2**j*bottom[1]<base[0]:
        boxes.append(times(2**j,bottom))
        j+=1
    assert boxes[-1][1]<base[0]<base[1]<2*boxes[-1][0]
    assert boxes[1]==T and boxes[2]==middle
    # Every interior cut maps via the same ceiling on both adjacent
    # unfiltered lattices. Verify counts for a forced old join as well.
    snap=[]
    for r in (1,p,q,D):
        period=108*r
        A=precise_ceil(period,bottom)
        B=precise_ceil(period,base)
        endpoints=[precise_ceil(period,b) for b in boxes]+[B]
        assert sum(v-u for u,v in zip(endpoints,endpoints[1:]))==B-A
        t=precise_ceil(period,T)
        m=precise_ceil(period,middle)
        u=precise_ceil(period,old)
        assert A<t<m<u<B and (t-A)+(m-t)+(u-m)+(B-u)==B-A
        snap.append((r,m%r,u%r))
    f=[2**j for j in range(len(boxes))]
    assert sum(F(1,d) for d in f)<2
    assert sum(F(1,d*d) for d in f)<F(4,3)
    print("actual low-band count and clipped lattice residue cuts",len(boxes),snap)


def exact_boundary_control():
    # The join 7 is on all projected lattices and its integers are
    # nonunits at the marked primes. They must stay in the pieces.
    a,j,b=F(7)-F(2,108*D),F(7),F(7)+F(9,108*D)
    for r in (1,p,q,D):
        period=108*r
        first=list(range(ceil(period*a),ceil(period*j)))
        second=list(range(ceil(period*j),ceil(period*b)))
        assert first+second==list(range(ceil(period*a),ceil(period*b)))
        assert second[0]==7*period and second[0]%r==0
        for sign in (-1,1):
            assert [sign*u for u in first+second].count(sign*7*period)==1
    for lo,hi in ((a,j),(j,b),(a,b)):
        direct=[k for k in range(ceil(108*D*lo),ceil(108*D*hi)) if gcd(k,D)==1]
        reconstructed=sum(mu*len(range(ceil(108*(D//ell)*lo),ceil(108*(D//ell)*hi)))
                          for ell,mu in ((1,1),(p,-1),(q,-1),(D,1)))
        assert reconstructed==len(direct)
    assert len(sections(F(3,7),F(3,7)*F(90,11)))==4
    print("exact nonunit join: retained once per sign before Mobius cancellation")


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

    def gate(self,j,r):
        m=self.m(j)
        return m*(m+24)%r==0

    def disk(self,j,Y):
        return self.A*(self.x+j)**2<=Y-self.a0


def affine(z):
    return Row(11+216*z,8+216*z)


def native_at(j,s_target,offsets):
    solutions=[[z for z in range(r) if (affine(z).m(j)+a)%r==0]
               for r,a in zip((p,q),offsets)]
    if not all(solutions):
        return None
    a,b=[ss[-1] for ss in solutions]
    z0=(a*q*pow(q,-1,p)+b*p*pow(p,-1,q))%D
    z=(s_target-11)//216
    row=affine(z-(z-z0)%D)
    assert row.s-row.t==3 and gcd(row.s,row.t)==1
    assert all((row.m(j)+a)%r==0 for r,a in zip((p,q),offsets))
    return row


def nearest_coprime(lo,hi,r,from_top):
    if from_top:
        k=hi-1
        while gcd(k,r)!=1:
            k-=1
    else:
        k=lo
        while gcd(k,r)!=1:
            k+=1
    assert lo<=k<hi
    return k


def literal_window(row,j,phase):
    atom=row.m(j)
    Z=atom-F(2,5)
    assert F(X,3)<Z<X and row.a0<=Z-H and row.m(j)%216==phase
    c,b=2+j*row.s,2+j*row.t
    assert (row.s-b)**2+(row.t+c)**2==atom
    assert (row.s+b)**2+(row.t-c)**2==atom+24
    assert not row.disk(j,Z) and row.disk(j,Z+H)
    assert int(row.disk(j,atom))-int(row.disk(j,atom-H))==1
    assert int(row.disk(j,atom+H))-int(row.disk(j,atom))==0
    return Z


def native_switch(phase,offsets,params):
    L,G,base,T,old=params
    target=73*L[0]/G[1]
    for j in sorted(range(floor(target)-108,floor(target)+217),key=lambda j:abs(j-target)):
        if affine(0).m(j)%216!=phase or gcd(j,D)!=1:
            continue
        row=native_at(j,5*isqrt(X)//(11*j),offsets)
        if row:
            break
    else:
        raise AssertionError("failed to construct independent switch row")
    Z=literal_window(row,j,phase)
    S0,S1=square_root(row.A*(Z-row.a0))
    assert H*T[1]<S0<S1<2*H*T[0]
    assert F(7,5)<S0/(H*T[1])<S1/(H*T[0])<F(3,2)
    for i in (0,1):
        Y=Z+i*H
        R=Y-row.a0
        assert 4*G[0]*square_root(row.A*R)[0]/H>4*T[1]
        # Same genuine mark remains near both literal centers.
        radius=(Y-row.a0)/row.A
        assert (row.x+j-F(1,100))**2<radius<(row.x+j+F(1,100))**2

    for ell,mu in ((1,1),(p,-1),(q,-1),(D,1)):
        r=D//ell
        period=108*r
        lo=precise_ceil(period,T)
        mid=precise_ceil(period,times(2,T))
        hi=precise_ceil(period,old)
        first=nearest_coprime(lo,mid,r,True)
        second=nearest_coprime(mid,hi,r,False)
        assert T[1]<=F(first,period)<2*T[0]<2*T[1]<=F(second,period)<old[0]
        for u in (first,second):
            for sign in (-1,1):
                k=ell*u*sign
                assert gcd(k,D)==ell and F(k,108*D)==F(sign*u,period)
                projected=sum(a for d,a in ((1,1),(p,-1),(q,-1),(D,1)) if k%d==0)
                assert projected==(ell==1)
        A=row.A%D
        B=4*(row.s+row.t)%D
        C=(row.A-4)%D
        vals=(((A*k+B)*k+C)%D for k in range(j,j+period*ell,period))
        hits=sum(v*(v+24)%D==0 for v in vals)
        local=1
        for r0 in (p,q):
            if ell%r0==0:
                local*=sum(row.gate(u,r0) for u in range(r0))
        assert hits==local>0
        assert F(mu*hits,108*D)==F(mu,period)*F(local,ell)
    print("native branch switch, phase and shift, S/(HT) milli",
          phase,j,floor(1000*S0/(H*T[1])),ceil(1000*S1/(H*T[0])))


def high_join(params):
    L,G,base,T,old=params
    row=native_at(0,isqrt(X)//2,(0,0))
    assert row is not None and row.m(0)%216==181
    Z=row.a0+F(row.A,3)
    assert F(X,3)<Z<X and row.a0<=Z-H
    clips=[]
    for i in (0,1):
        R=Z+i*H-row.a0
        sr=square_root(row.A*R)
        ar=(square_root(F(row.A,H)*G[0])[0],
            square_root(F(row.A,H)*G[1])[1])
        support=(20*(ar[0]+sr[0]*G[0]/H),20*(ar[1]+sr[1]*G[1]/H))
        for r in (1,p,q,D):
            period=108*r
            left=precise_ceil(period,base)
            right=precise_ceil(period,support)
            assert right>left and F(left,period)<support[0]
            assert F(right,period)>support[1]
        clips.append(floor(support[0]/base[1]))
    print("literal high support beyond N0, floor ratios",clips)


def geometric_bills(params):
    L,G,base,T,old=params
    a=times(F(1,2),T)[0]
    starts=sections(a,base[0])
    first_inverse=sum(1/n for n in starts)
    second_inverse=sum(1/n**2 for n in starts)
    assert first_inverse<2/a and second_inverse<F(4,3)/a**2
    # At the true lower edge the inverse-square far scale has
    # the same H/(LG) size as the inverse-linear one.
    a_test=base[0]/(2*L[1])
    assert a==a_test
    B_test=H/G[0]
    assert F(X,a*L[1]**2)==F(512*H,L[1]*G[0])
    assert F(X*X,B_test*a*a*L[1]**3)==F(512**2*H,L[1]*G[0])
    c=F(3,79)
    near=[1/a]
    while near[-1]<c:
        near.append(min(c,2*near[-1]))
    assert sum(near)<3*c
    far=[c]
    while far[-1]<54*D:
        far.append(min(F(54*D),2*far[-1]))
    assert sum(1/w for w in far)<3/c
    s=F(X,32768*L[1])
    S=[]
    while s<2*X:
        S.append(s)
        s*=2
    below=sum(s<a*H for s in S)
    assert sum(min(F(1),a*H/s) for s in S)<below+2
    print("distance bills, near and far rings, saturated S slots",len(near),len(far),below)


if __name__=="__main__":
    assert X==1024**192 and H**3==X**2
    assert all(1024<=r<=2048 and r%4==1 and all(r%d for d in range(2,isqrt(r)+1)) for r in (p,q))
    params=parameters()
    actual_join(params)
    exact_boundary_control()
    native_switch(73,(0,24),params)
    native_switch(181,(24,0),params)
    high_join(params)
    geometric_bills(params)
    print("PASS unfiltered projected joins, native pairing switch, high support, and inverse-square bill")
