from fractions import Fraction as Q
from itertools import product

def forms(p,q):
    u = q*q-5*p*p
    s = q*q+10*p*q+5*p*p
    return u, 15*s*s-14*u*u

for a,b in ((1,0),(0,1),(2,1),(3,-2)):
    p,q,g = 2*a*b, a*a+5*b*b, a*a-5*b*b
    x = a**4+20*a**3*b+30*a*a*b*b+100*a*b**3+25*b**4
    assert forms(p,q) == (g*g,15*x*x-14*g**4)

assert forms(0,1) == (1,1)
assert forms(1,0) == (-5,25)
u,f = forms(2,69)
assert (u,f) == (4741,15959**2)
assert 68**2 < u < 69**2

for p,q in product(range(3),repeat=2):
    if p or q:
        u,f = forms(p,q)
        assert u%3 and f%3==1
for p,q in product(range(25),range(0,25,5)):
    if p%5:
        u,f = forms(p,q)
        assert u%25 in (5,10,15,20) and f%125 in (25,50,75,100)


from math import gcd

for p,q in product(range(8),repeat=2):
    if (p%2) or (q%2):
        u,f=forms(p,q)
        assert u%2 or u%8==4
for a,b in product(range(-8,9),repeat=2):
    if not (a or b):continue
    P,Q0,G=2*a*b,a*a+5*b*b,a*a-5*b*b
    q,eta=Q(P,Q0),Q(G,Q0)
    assert eta**2==1-5*q*q
    for h in (eta,-eta):
        if h==-1:
            assert q==0
            ar,br=0,1
        else:
            ar,br=1+h,q
        Q1=ar*ar+5*br*br
        assert Q(2*ar*br,Q1)==q
        assert Q(ar*ar-5*br*br,Q1)==h
for q,w in [(Q(0),Q(1)),(Q(0),Q(-1))]:
    for eta in (1,-1):
        a,b=(1,0) if eta==1 else (0,1)
        m=a*a+5*b*b
        d=m*m*w/eta
        p=2*a*b
        u,f=forms(p,m)
        assert d*d==f
        assert Q((a*a-5*b*b)*d,m**3)==w
print('Two quotient maps and inverse projective normalization, local twist exclusions, and exceptional points PASS.')
