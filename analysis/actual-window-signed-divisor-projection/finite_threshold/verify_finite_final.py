"""Exact final finite-window gates; Python standard library only.

Analytic inputs and their scopes are stated in FINITE_WINDOW_THEOREM.md.
This checks their numerical assembly, not the infinite lemmas by sampling.
"""
from fractions import Fraction as F
from math import isqrt

TICKS = 10**18
DELTA = F(35, 10**11)
COEF = (F(7041247172467641,TICKS), F(10243819122878448,TICKS),
        F(5469663764095373,TICKS))
BASE = (224201827084073,225001625411569,226886806759915)
OLD = 224202377299180
OLD_DELTA = F(OLD-BASE[0]-2,TICKS)
EPS = F(1,2**220)

def ceil18(x):
    return -(-x.numerator*TICKS//x.denominator)

def sqrt_up(x):
    scale=2**300
    return F(isqrt(x.numerator*scale*scale//x.denominator)+1,scale)

def gate(s,t,Csp,scope,budget=DELTA):
    x=2**s; z=21*2**(s-6); C=F(2,3)*x
    logz=F(69,100)*(s-2)                 # strict lower bound
    L=max(F(128),F(25,36)*(s-1))        # upper bound for max(128,log z)
    assert z>=3**99 and Csp*Csp>=F(51,50)*L and Csp<=50
    S=F(15,8)*L; r=isqrt(z)
    B=(F(227,200)+F(547,100)/logz)/r
    B+=F(427,1000)/(z*logz)+F(5*3**40,4*z)
    R=(24*B+F(3936,25*z))*F(2500,24649)
    R+=(139*(1+F(25,18)*s)+512)/C
    Phi=9*S/C
    assert Phi<F(1,16)                  # together with ||H||^2<369/50 gives ||J||<3
    qlog=F(104,69)*z
    # The weaker D32 already suffices; the separately proved D=2^48 is optional.
    assert F(x,32)>100+10*2**33+220
    # Weighted lattice endpoints: each <=1000(q/sqrt X+q^2/X).
    assert F(x,2)>qlog+230 and x>2*qlog+230
    assert x>qlog+70
    A=COEF[scope]*Csp
    assert 0<t<F(48,10**9)
    factor=F(217) if scope else 1+F(1,TICKS)
    norm=(F(227 if scope else 225,10**6)+A*t/3)/(216 if scope else 1)
    signed=factor*(sqrt_up(norm*Phi)+3*EPS)
    parts=(A*t/3,factor*(R+Phi+3*EPS)/t**2,2*signed/t)
    loss=sum(parts)
    assert loss<budget
    tv=1 if scope else 2
    cap=BASE[scope]+ceil18(loss)+tv
    print(('full','even','odd')[scope],s,'loss-ceil-1e18',ceil18(loss),
          'cap-ticks',cap,'parts',tuple(ceil18(p) for p in parts))
    if budget==OLD_DELTA:
        assert cap<OLD
    return loss

def barrier(s,scope,budget=DELTA):
    # Only an obstruction within the displayed conservative analytic family.
    zmax=F(69,208)*2**s
    lo=max(F(128),F(69,100)*(s-2)); hi=F(25,36)*s
    K=24*F(2500,24649)*(F(227,200)+F(547,100)/hi)
    factor=217 if scope else 1
    ratio=F(9,16)*COEF[scope]**4*(F(51,50)*lo)**2
    ratio*=factor**2*K*K/zmax/budget**6
    assert ratio>1
    print('family-barrier',s,('full','even','odd')[scope],
          'ratio-lower-1e9',ratio.numerator*10**9//ratio.denominator)

if __name__=='__main__':
    gate(178,F(9,2**30),F(23,2),0)
    gate(196,F(3,2**29),F(12),1)
    gate(192,F(23,2**31),F(47,4),2)
    gate(174,F(29,2**31),F(23,2),0,OLD_DELTA)
    for s,scope,budget in ((177,0,DELTA),(195,1,DELTA),(191,2,DELTA),
                           (173,0,OLD_DELTA)):
        barrier(s,scope,budget)
