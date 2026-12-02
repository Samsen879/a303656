"""Offline exact controls for the pinned totient progression bound."""
from fractions import Fraction as F
from itertools import product
from math import gcd

from totient_stage import (
    density_factor, error_bound, inverse_zeta2, merge_pins, phi, reduce_pin, totient_prefix
)


def directed_error(total,main_factor):
    low,high=inverse_zeta2()
    return max(abs(total-main_factor*low),abs(total-main_factor*high))


def direct_weight(scale,n):
    return sum(gcd(x,scale*n)==1 for x in range(1,scale*n+1))


def generic_controls():
    for scale,modulus in ((1,1),(1,15),(2,60),(6,18),(12,90)):
        for a,Z in product((0,1,3,5,16,20),(F(0),F(1,2),F(1),F(17,2),F(67,2),F(81))):
            total=totient_prefix(scale,modulus,a,Z)
            exact=sum(direct_weight(scale,n) for n in range(1,Z.__floor__()+1) if (n-a)%modulus==0)
            assert total==exact
            assert directed_error(total,density_factor(scale,modulus,a)*Z**2/2)<=error_bound(scale,Z)
    assert all(density_factor(6,18,a)==density_factor(6,18,0) for a in range(18))
    assert direct_weight(12,6)!=direct_weight(12,1)*direct_weight(1,6)
    print("Exact finite Möbius sums checked with real cuts and shared fixed factors.")


def chart_coefficient_controls():
    Dm=24*120
    assert density_factor(1,1,0)==1 and density_factor(2,1,0)==F(4,3)
    for h in range(15):
        D=gcd(h,15)
        E=15//D
        den=E**2*D*phi(D)
        assert density_factor(1,15,h)/den==F(1,Dm)
        assert density_factor(2,15,h)/den==F(4,3*Dm)
        for parity in range(4):
            a,Q=merge_pins((h,15),(parity,4))
            assert Q==60 and a%4==parity
            assert density_factor(2,60,a)==density_factor(2,15,h)/4
            # A further 1/4 comes from the unchanged mod-4 rectangle factor.
            assert density_factor(2,60,a)/(4*den)==F(4,3*Dm*16)
    print("All reduced mod-15 classes and the four native mod-4 lifts have the pinned factors.")


def weighted_endpoints():
    # f(x) is 2 at x=1, -1 on (1,16), 3 at x=16, and 1/2 on (16,20].
    f=lambda x: (F(2) if x==1 else F(-1) if x<16 else F(3) if x==16 else F(1,2))
    l,u=F(1),F(20)
    variation=F(3)+4+F(5,2)
    integrated=-(16**2-1)/F(2)+(u**2-16**2)/F(4)
    endpoint_totals={}
    for lc,rc in product((False,True),repeat=2):
        total=sum(phi(2*n)*f(n) for n in range(1,21) if (n>1 or lc) and (n<20 or rc))
        limit=density_factor(2,1,0)*integrated
        error=(abs(f(l))+abs(f(u))+variation)*error_bound(2,u)
        assert directed_error(total,limit)<=error
        endpoint_totals[lc,rc]=total
    assert endpoint_totals[True,True]-endpoint_totals[False,True]==2
    assert endpoint_totals[True,True]-endpoint_totals[True,False]==8
    print("Signed bounded-variation test keeps a singleton spike and all four endpoint conventions.")


def physical_endpoints(n):
    X=F(n)+F(3,4)
    Z=F(n,2)+F(1,4)
    one=(0,X.__floor__())
    two=(X.__floor__(),(2*X).__floor__())
    two_upper=(Z.__floor__(),(2*Z).__floor__())
    assert [l<n<=u for l,u in (one,two,two_upper)]==[True,False,True]
    assert one[1]-one[0]==n and two[1]-two[0]==n+1 and two_upper[1]-two_upper[0]==n//2


def native(a_label,b_label,n,U,V,chart,target):
    s,t=(3**c+5**d for c,d in (a_label,b_label))
    assert n%60==8 and t>s and (t-s)%2==0
    assert 0<=U[0]<=U[1] and 0<=V[0]<=V[1]
    assert sum(x*x for x in U)==n-s and sum(x*x for x in V)==n-t
    dx,dy=U[0]-V[0],U[1]-V[1]
    sx,sy=U[0]+V[0],U[1]+V[1]
    H=(t-s)//2
    if chart=="O":
        assert all(x%2 for x in (dx,dy,sx,sy))
        a0,b0,c0,d0=(dx+dy)//2,(dx-dy)//2,(sy-sx)//2,(sx+sy)//2
        a,b,c,d=d0,-c0,-b0,a0
        J=H
        scale=2
    else:
        assert not any(x%2 for x in (dx,dy,sx,sy)) and H%2==0
        a0,b0,c0,d0=dx//2,dy//2,-sy//2,sx//2
        a,b,c,d=-c0,-d0,a0,b0
        J=H//2
        scale=1
    assert (a,b,c,d)==target and a>max(abs(b),abs(c),abs(d))
    g=gcd(a,b)
    A=a//g
    assert a*d-b*c==J and J%g==0
    modulus=60 if H%2 else 15
    if chart=="O":
        assert phi(scale*A)==phi(A if A%2 else 2*A)
    else:
        assert scale==1
    assert totient_prefix(scale,modulus,A,F(A))==phi(scale*A)
    assert totient_prefix(scale,modulus,A,F(A)-F(1,10))==0
    physical_endpoints(n)
    print(f"Native ({s},{t}), n={n}, chart {chart}: g={g}, A={A}, actual weight={phi(scale*A)}, exact physical endpoints.")
    return a,g,A


def native_controls():
    native((0,0),(2,0),308,(9,15),(3,17),"E",(16,-6,3,-1))
    _,_,even=native((1,0),(2,1),248,(10,12),(3,15),"O",(20,-7,-5,2))
    _,_,odd=native((0,0),(3,4),2828,(15,51),(24,40),"O",(65,-26,10,1))
    a,g,A=native((0,0),(3,4),3548,(39,45),(36,40),"O",(80,-5,1,4))
    assert (even,odd)==(20,5) and density_factor(2,60,even)==density_factor(2,60,odd)==F(1,48)
    assert phi(2*even)==16 and phi(even)==8
    # A unit substitution at the native singular 5-class changes the main coefficient.
    assert density_factor(2,60,A)==F(5,192)==F(5,4)*density_factor(2,60,even)
    reduced=reduce_pin(g,a,60)
    assert (g,A)==(5,16) and reduced==(4,12) and A%12==4 and A%60!=4
    assert merge_pins(reduced,(A%15,15))==(16,60)
    assert reduce_pin(g,a+1,60) is None
    print("Negative native controls: unit-only main factor gives 5/192 instead of 1/48, and division modulo 60 loses A=16.")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so all exact checks execute.")
    generic_controls()
    chart_coefficient_controls()
    weighted_endpoints()
    native_controls()


if __name__=="__main__":
    main()
