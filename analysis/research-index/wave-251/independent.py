from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from runpy import run_path

def sqrt_bound(x,scale):
    n=isqrt(x.numerator*scale**2//x.denominator)
    return F(n+1,scale)
def log_interval(x):
    u=(x-1)/(x+1)
    base=2*sum(u**(2*j+1)/F(2*j+1) for j in range(24))
    return base,base+2*u**49/(49*(1-u*u))
l2,h2=log_interval(F(2))
a,b=log_interval(F(21,16))
assert F(693147,10**6)<l2<h2<F(693148,10**6)
assert F(3044522,10**6)<a+4*l2<b+4*h2<F(3044523,10**6)
A=1/(1-F(291803558458345998,10**24))
alpha=A-1
beta=F(271012667259755671613,10**24)*A
unit=10**18
base=224201585006408
f=1+F(1,unit)
eps=F(1,2**220)
assert F(155939737338825054521745,695533608)<base
p5=F(1)
for p in [3,7,11,19,23]:
    p5*=1-F(1,p*p)
assert p5==F(88473600,102932291)
assert p5*F(891,500)*F(22,7)/8/(1-F(67,860160))<F(301,500)

separate=run_path("archive/root_window_gate.py")["evaluate"]
for s,w,use_inert,expected in [(76,F(149,1000),True,773686264),(77,F(143,1000),False,616605428)]:
    Z=21*2**(s-6)
    C=F(693147,10**6)*2**s
    lo=F(3044522+(s-6)*693147,10**6)
    hi=F(3044523+(s-6)*693148,10**6)
    assert Z>=3**31 and lo>F(103,2) and C>=2*Z
    assert F(104,69)*Z+230<2**(s-1)
    assert 2**(s-5)>10*2**33+320
    assert C>10**18 and 2**(s-1)>230
    S=F(891,500)*(hi+F(1,2)/lo)
    phi=F(50,9)*(F(3,2)*(S-lo)+F(8,5))/C+(F(325,108)*Z+F(775,72)*S)/C**2
    assert phi<F(1,16)
    W=sqrt_bound(F(761,100)*hi,10**12)
    sig=F(50,9)*(W-F(63,5))/C+(F(325,108)*Z+F(80,27)*W)/C**2 if use_inert else phi
    # Outward small integer ceilings are sufficient without evaluating exp(C).
    split=sqrt_bound(F(301,500)*hi,10**6)
    t=F(8,225)*w/split
    h=F(4*10**10,12**12)
    delta=F(2869,600)*h*(w-beta)**12/(A**11*w*w)
    norm=split**2/(F(8,225)**2*A**3)*(F(7,20)*alpha+F(31,100)*beta)+delta/t**2
    tail=F(12,isqrt(isqrt(Z**3)))+F(168,isqrt(isqrt(isqrt(Z**7))))+(6019+10*hi+F(37)/lo)/Z
    R=F(101,100)*F(2500,24649)*(24*tail+F(3936,25*Z))+(20000*(1+F(25*s,18))+512)/C
    rest=unit*(delta+f*(R+phi+3*eps)/t**2+6*f*eps/t)
    factor=2*f*unit
    # Independent exact comparisons at the two neighboring ticks.
    assert 0<(expected-1-rest)/factor
    assert ((expected-1-rest)/factor)**2<sig*norm<((expected-rest)/factor)**2
    cap=base+expected+2
    ref=separate(s,w,use_inert)
    assert (ref["payment_ticks"],ref["cap_ticks"])==(expected,cap)
    print("whole-window directed gate",s,expected,cap)

patch=Path("sources/2135/README.md").read_text()
assert "have nonzero reductions" in patch and "inert places above 3 and 7" in patch
print("2135 inert-content wording patch verified")
