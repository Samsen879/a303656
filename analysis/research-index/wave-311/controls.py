"""Exact controls for the switch, shared-coordinate partition, and reserves."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from pathlib import Path
import sys

here=Path(__file__).resolve().parent


def subset_and_switch():
    history,targets=7,(11,19)
    labels=[3**(2*u)+5**(18*v) for u,v in product(range(4),repeat=2)]
    mu=[(h,F(history,16*(history-1))) for h in labels if h%history!=2]
    mass=sum(w for _,w in mu)
    grid=list(product(*(range(q) for q in targets)))
    subsets=[j for n in range(3) for j in combinations(range(2),n)]
    def v(q,t,h):
        return F(1-q*(t==h%q),q-1)
    def avg(values):
        return sum(values,F())/len(values)
    def component(t,J):
        return sum(w*prod(v(targets[i],t[i],h) for i in J) for h,w in mu)
    for t in grid:
        literal=sum(w*prod(1+v(q,z,h) for q,z in zip(targets,t)) for h,w in mu)
        assert literal==sum(component(t,J) for J in subsets)
        assert component(t,())==mass
    for J,J2 in combinations(subsets,2):
        assert avg([component(t,J)*component(t,J2) for t in grid])==0
    for J in subsets[1:]:
        p=targets[J[-1]]
        bins=[sum(w for h,w in mu if h%p==u) for u in range(p)]
        upper=F(p,(p-1)**2)*sum(w*w for w in bins)*prod(F(1,targets[j]-1) for j in J[:-1])
        assert avg([component(t,J)**2 for t in grid])<=upper

    for d in (-F(3,2),F(0),F(7,4)):
        z,a=F(5,7),F(11,8)
        vals=[F(i,3) for i in range(9)]
        def g0(s):
            return 1-s/z
        def chosen(s):
            return max(g0(s),0) if d>=0 else g0(s)
        for s in vals:
            g=chosen(s)
            assert g+s/z>=1 and g*g<=g0(s)**2
            assert -2*a*g*d==-2*a*g0(s)*d-2*a*max(d,0)*max(s/z-1,0)
        for s,t in combinations(vals,2):
            assert abs(chosen(s)-chosen(t))<=abs(s-t)/z
        raw=avg([chosen(t) for t in vals])
        assert avg([(chosen(t)-raw)**2 for t in vals])<=avg([(t-avg(vals))**2 for t in vals])/z**2
    print("shared exponents, target-only subset orthogonality, last-prime Jensen and all switch signs")


def reserves():
    lam=F(8,225)/F(5008291,10**6)
    w=F(13,100)
    t=lam*w
    assert t==F(41600,45074619)
    peak=11*w/13
    assert peak**11*(w-peak)**2/w**4==F(4*11**11,13**13)*w**9
    mark=F(7,9)*(F(81,85)**2+F(1109,520200))
    assert mark<1
    assert F(761,100)*42<18**2 and (18+F(1,10**12))/F(99,100)<20
    assert (1+F(4,4)+F(4,8))*sum(F(1,3**e)for e in range(4))==F(100,27)
    inert=F(27,100)*20*F(7,6)
    assert inert==F(63,10) and 2*inert/w-1<128
    f=1+F(1,10**18)
    assert 10*f*F(1,2**220)*(1/t**2+128/t)<F(1,10**18)
    assert F(1,2**215)<F(1,10**18)
    for X in (F(401,4),F(1189,8),F(407,4),F(101)):
        N=(2*X).__floor__()-X.__floor__()
        assert abs(N-X)<=F(1,2)
        for s in (28,28,11,42):
            assert (2*X-s).__floor__()-(X-s).__floor__()==N
    print("s61 floor maximum, marked second moment, 128 supremum, exact AP and periodic-head reserves")


def projected_high():
    p=here/"sources/2464/invoice.py"
    source=p.read_text()
    assert source.count("72300716")==2
    assert source.count("1016160723")==1
    source=source.replace("72300716","0").replace("1016160723","943860007")
    args=sys.argv[:]
    sys.argv=[str(p),str(here/"sources/wave-309")]
    try:
        exec(compile(source,str(p),"exec"),{"__name__":"audit"})
    finally:
        sys.argv=args


if __name__=="__main__":
    subset_and_switch()
    reserves()
    if "--high" in sys.argv:
        projected_high()
