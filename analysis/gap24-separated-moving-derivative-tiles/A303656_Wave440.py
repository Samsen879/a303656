#!/usr/bin/env python3
"""Independent exact checks for the row-dependent separated derivative tiles."""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd,isqrt
from pathlib import Path
from runpy import run_path
import sys

PIN="65db2fc47acbe6eec02dc6b31f88208078a15409ff816afde2cb5042d6d094d2"
HELPER="51c579ba05834fc27dc038974cacda56e34789a27ec4118c045abc35ee14f58a"
E,W=1080,7
X,H,K=W**288,W**192,W**96


def tile(x,y,r2,eta):
    assert 0<=x<4 and 0<=y<4
    a,b,side=F(),F(),F(4)
    while side>=eta:
        # Compare the two real extrema to +/-8*side by squaring
        # only after checking the signs, so no rounded ratios are used.
        low=a-8*side
        if low>=0 and low*low>=r2*(b+side)**2:
            return (a,b,side,1)
        upper=a+9*side
        if b>0 and upper*upper<=r2*b*b:
            return (a,b,side,-1)
        side/=2
        if x>=a+side:
            a+=side
        if y>=b+side:
            b+=side
    return None


def moving(helper):
    geom=run_path(str(helper))
    residue,step=geom["merge"](656,E,1,geom["CC"])
    residue,step=geom["merge"](residue,step,0,geom["NN"])
    bound,top=geom["parameter"],geom["top"]
    Q,u=top(bound(X//16000,residue,step),1)
    A=Q*Q+u*u
    Qp,up=top(bound(2*A,residue,step),-1)
    Ap=Qp*Qp+up*up
    a,ap=A+F(36,A)-12,Ap+F(36,Ap)-12
    q,qp=53,61
    assert W**2 <= q < qp < 2*W**2  # fixed b=1/144, beta=1/96
    d=gcd(Q,Qp)
    assert d**100 < X and (Qp-Q)**48>X**7 and gcd(q*qp,Q*Qp)==1
    assert X<10**6*A and 1000*Ap<X and F(199,100)<F(Ap,A)<F(201,100)
    for phase in (73,181):
        geom["marked"](q,Q,u,phase)
        geom["marked"](qp,Qp,up,phase)

    left,center,right=F(2*X,5),F(X,2),F(3*X,5)
    z0=F(11*X,20)  # Match away from the midpoint, inside the real start interval.
    delta=right-left
    lam=F(1,W**24)
    h0=100*q*Q//W**48
    h=next(h for h in range(h0,h0+12) if h%q and h%(Q//d))
    x=F(h,q*K)
    for i in (0,1):
        for ip in (0,1):
            tau,taup=a-i*H,ap-ip*H
            s=taup-tau
            nu=delta*s/X**2
            assert s>F(X,17000) and nu>100*lam
            def ratio2(Z):
                return A*(Z-tau)/(Ap*(Z-taup))
            r2=ratio2(center)
            ends=(ratio2(left),ratio2(right))
            # Both square roots exceed 7/10. Thus the difference between
            # roots is <= the squared difference divided by 7/5.
            assert min(r2,*ends)>F(49,100)
            assert max(abs(t-r2) for t in ends)<F(7,5)*nu
            eta=nu  # Exact actual stopping parameter on this fixture.

            target=F(h*qp,q)**2/ratio2(z0)
            hp0=isqrt(target.numerator//target.denominator)
            hp=next(hp for hp in range(hp0,hp0+12) if hp%qp and hp%(Qp//d))
            y=F(hp,qp*K)
            crossed=(Ap*x*x*taup-A*y*y*tau)/(Ap*x*x-A*y*y)
            assert left<crossed<right and abs(crossed-z0)<X/10000
            assert x*x<ends[0]*y*y and x*x>ends[1]*y*y
            assert F(70,W**48)<F(h,q*Q)<F(130,W**48)
            assert F(70,W**48)<F(hp,qp*Qp)<F(130,W**48)
            assert F(1,10)<abs(x-y)<2
            # A midpoint-only lambda cutoff accepts a false separated tile.
            false=tile(x,y,r2,lam)
            assert false is not None
            # The actual motion-dependent mask omits the crossing point.
            assert tile(x,y,r2,eta) is None

            # On these same rows a wide-difference genuinely separated pair
            # survives. Its two normalized physical frequencies nearly agree.
            alt0=100*qp*Qp//W**48
            alt=next(j for j in range(alt0,alt0+12) if j%qp and j%(Qp//d))
            yalt=F(alt,qp*K)
            good=tile(x,yalt,r2,eta)
            assert good is not None and F(1,10)<abs(x-yalt)<2
            A0,B0,width,side=good
            for r in ends:
                if side>0:
                    assert A0>width and (A0-width)**2>r*(B0+width)**2
                else:
                    assert B0>0 and (A0+2*width)**2<r*B0**2
    return (X.bit_length(),(q,qp),d)


def crt(a,m,b,n):
    assert gcd(m,n)==1
    return (a+m*((b-a)*pow(m,-1,n)%n),m*n)


def holes():
    # Native pivots with an active quotient progression and active neutral
    # exclusions on both sides of one small rectangle.
    q,qp=53,61
    stride=E*q*qp
    d=W**48-(W**48-1)%stride
    seed,step=crt(659,E,1,q)
    seed,step=crt(seed,step,1,qp)
    target=W**144//(100*d)
    n=target-(target-seed)%step
    Q,Qp=d*n,d*(n+stride)
    assert gcd(Q,Qp)==d and gcd(Q*Qp,q*qp)==1
    geom=run_path(sys.argv[2])
    for a,p in ((Q,q),(Qp,qp)):
        assert a%E==659 and gcd(a,a-3)==1
        geom["marked"](p,a,a-3,73)
    def side(p,pivot):
        modulus=pivot//d
        center=(p+1)*modulus
        near=p*((center+p-1)//p)
        # Keep a whole literal interval, with both sorts of congruence
        # holes and one extra contiguous optional deletion.
        indices=list(range(center-3,near+4))
        blank=set(range(center-2,center))
        assert any(h%p==0 for h in indices)
        assert center%modulus==0 and center%p
        assert blank and all(h in indices for h in blank)
        assert F(1,2*W**48)<F(indices[0],p*pivot)<F(indices[-1],p*pivot)<F(2,W**48)
        kept=[h for h in indices if h%p and h%modulus and h not in blank]
        assert kept and min(blank) not in kept
        return [F((-1)**h,1) if h in kept else F() for h in indices]

    aa,bb=side(q,Q),side(qp,Qp)
    def prefix(values):
        result=[]
        total=F()
        for v in values:
            total+=v
            result.append(total)
        return result
    n,m=len(aa),len(bb)
    sa,sb=prefix(aa),prefix(bb)
    def f(i,j):
        if i==n or j==m:
            return F()
        return 1/(2+F(i,n)-F(j,m))
    direct=sum(aa[i]*bb[j]*f(i,j) for i in range(n) for j in range(m))
    completed=sum(sa[i]*sb[j]*(f(i,j)-f(i+1,j)-f(i,j+1)+f(i+1,j+1))
                  for i in range(n) for j in range(m))
    assert direct==completed and direct
    assert abs(completed)<=max(map(abs,sa))*max(map(abs,sb))*sum(
        abs(f(i,j)-f(i+1,j)-f(i,j+1)+f(i+1,j+1)) for i in range(n) for j in range(m))
    return n,m


if __name__=="__main__":
    assert len(sys.argv)==3
    assert sha256(Path(sys.argv[1]).read_bytes()).hexdigest()==PIN
    assert sha256(Path(sys.argv[2]).read_bytes()).hexdigest()==HELPER
    print("Moving native control (bits, anchors, gcd):",moving(sys.argv[2]))
    print("Exact 2D summation across native holes, grid:",holes())
    assert F(1,6)<F(11,60)
    print("PASS: static false tile, true moving strip, true separated tile, exact holes")
