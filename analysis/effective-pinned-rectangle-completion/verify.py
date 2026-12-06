"""Offline exact controls for explicit pinned rectangle completion."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

from completion import (
    check_box, density, progression,
)


def independent_count(Q,e,pin,k,left,right):
    return sum(gcd(x,Q)==1 and (x-pin)%e==0 and (x*y-k)%Q==0 for x,y in product(left,right))


def endpoint_control():
    for left_closed,right_closed in product((False,True),repeat=2):
        seq=progression(F(-5),F(7),3,1,left_closed,right_closed)
        exact=[n for n in range(-5,8) if (n-1)%3==0
               and (left_closed or n!=-5) and (right_closed or n!=7)]
        assert list(seq)==exact
        assert abs(len(seq)-4)<=1
    left=progression(F(-10,3),F(8,3),3,0,False,True)
    zero=progression(0,0,1,0,True,True)
    empty=progression(0,0,1,0,False,True)
    assert list(left)==[-3,0] and list(zero)==[0] and not empty
    n,err=check_box(29,1,0,0,left,zero)
    assert n==1 and err>0
    assert check_box(1,1,0,0,left,zero)==(2,F(0))
    print("Real interval endpoint controls include the closed singleton and the empty interval.")


def local_controls():
    for p in (2,3,5,7,11,29):
        units=range(1,p)
        inverse={x:pow(x,-1,p) for x in units}
        classes=Counter(((x+y)%p,(inverse[x]+inverse[y])%p) for x,y in product(units,repeat=2))
        assert sum(n*n for n in classes.values())<=3*(p-1)**2
    for p,k in product((2,3,5),range(1,5)):
        q=p**k
        roots=Counter(x*x%q for x in range(q) if gcd(x,q)==1)
        assert max(roots.values())<=(4 if p==2 else 2)
    print("Exact prime fourth-moment and prime-power unit-root controls passed.")


def frequency_controls():
    # A shift by the pin character can enlarge the gcd by exactly e.
    Q,e,ell,b,u,k=60,4,15,0,3,1
    g=gcd(ell+u*Q//e,b*k,Q)
    assert g==e*gcd(k,Q)*gcd(ell,b,Q)==60
    print("Pin-frequency control: the gcd changes from 15 to 60.")

    # With multiplier zero the nonzero output frequency can have its full mass.
    prime=257
    left=progression(0,prime,1,0,True,False)
    right=progression(0,0)
    n,error=check_box(prime,1,0,0,left,right)
    assert n==256 and error==256-F(256,257)
    # Any universal constant furnished by the inherited complete estimate
    # without its gcd dependence would have to bound (p-1)/p^(3/4).
    assert (prime-1)**4>2**4*prime**3
    print("Zero multiplier control: a full period contributes 256 points to the singleton output.")


def small_pk_controls():
    for Q,e in ((8,4),(27,3),(25,5),(60,12),(180,60),(400,20)):
        pin=-7 if e==20 else 1
        left=progression(F(-2*Q,3),F(5*Q,4),7,pin,True,False)
        stride=11 if Q%11 else 13
        right=progression(F(-3*Q,2),F(4*Q,3),stride,2,False,True)
        for k in (0,1,5,15,Q//2):
            actual,err=check_box(Q,e,pin,k,left,right)
            assert actual==independent_count(Q,e,pin,k,left,right)
            if Q==180 and k==15:
                # Main-term rounding from exact progression lengths to real lengths.
                ell=F(5*Q,4)+F(2*Q,3)
                second=F(4*Q,3)+F(3*Q,2)
                real_x,real_y=ell/left.step,second/right.step
                diff=abs(actual-density(Q,e)*real_x*real_y)
                assert diff<=err+density(Q,e)*(real_x+real_y+1)
    print("Singular, unit and zero multipliers replayed across six composite or prime-power moduli.")


def native_chart(slabel,tlabel,n,u,v,rotA,rotB,rotc,rotd):
    s=3**slabel[0]+5**slabel[1]
    t=3**tlabel[0]+5**tlabel[1]
    assert n%60==8 and t>s and (t-s)%4==2
    assert sum(a*a for a in u)==n-s and sum(a*a for a in v)==n-t
    assert 0<=u[0]<=u[1] and 0<=v[0]<=v[1]
    dx,dy=u[0]-v[0],u[1]-v[1]
    sx,sy=u[0]+v[0],u[1]+v[1]
    assert dx%2==dy%2==sx%2==sy%2==1
    a,b,c,d=(dx+dy)//2,(dx-dy)//2,(sy-sx)//2,(sx+sy)//2
    assert (d,-c,-b,a)==(rotA,rotB,rotc,rotd)
    assert d>max(abs(a),abs(b),abs(c))
    a,b,c,d=rotA,rotB,rotc,rotd
    g=gcd(a,b)
    A,B=a//g,b//g
    H=(t-s)//2
    delta=H//g
    assert H==a*d-b*c==g*delta and A*d-B*c==delta
    D,E=gcd(A,15),15//gcd(A,15)
    if A%2:
        assert B%2==c%2==0
        x,y=B//2,c//2
        Q,e,step=D*A,D,2*E
        multiplier=(A*d-delta)//4
        assert 4*multiplier==A*d-delta
    else:
        assert B%2==c%2==1 and d%2==0
        x,y=B,c
        Q,e,step=4*D*A,4*D,E
        multiplier=A*d-delta
    assert gcd(x,Q)==gcd(step,Q)==1 and (x*y-multiplier)%Q==0
    assert gcd(A,multiplier)==gcd(A,delta) and 1<gcd(multiplier,Q)<Q
    left=progression(F(x)-F(1,2),F(x),step,x,False,True)
    right=progression(F(y)-F(1,2),F(y),step,y,False,True)
    assert check_box(Q,e,x,multiplier,left,right)[0]==1
    left_open=progression(F(x)-F(1,2),F(x),step,x,False,False)
    assert check_box(Q,e,x,multiplier,left_open,right)[0]==0
    first_X=F(n)+F(3,4)
    second_X=F(n,2)+F(1,4)
    assert 0<n<=first_X.__floor__() and not first_X.__floor__()<n<=(2*first_X).__floor__()
    assert second_X.__floor__()<n<=(2*second_X).__floor__()
    print(f"Native shifts ({s},{t}) at n={n}: A={A}, Q={Q}, e={e}, gcd={gcd(multiplier,Q)}. Exact cut atoms checked.")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    endpoint_control()
    local_controls()
    frequency_controls()
    small_pk_controls()
    native_chart((1,0),(2,1),248,(10,12),(3,15),20,-7,-5,2)
    native_chart((0,0),(3,4),2828,(15,51),(24,40),65,-26,10,1)
    print("The bound prices rectangle completion and endpoint rounding.")


if __name__=="__main__":
    main()
