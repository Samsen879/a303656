"""Independent signed derivative, transition exponent and atom checks."""
from fractions import Fraction as F
from collections import Counter
# Rational square roots of t and t-s give a direct check of the
# rationalized derivative, covering both positive and negative s.
for x,y in ((13,11),(11,13),(12,12),(31,20),(20,31)):
    t,s=x*x,x*x-y*y
    for A,B in ((7,11),(13,5),(x,y),(1,1)):
        derivative=F(A,2*x)-F(B,2*y)
        rationalized=F((A*A-B*B)*t-A*A*s,2*x*y*(A*y+B*x))
        assert derivative==rationalized
for a in [F(17,20),F(7,8),F(1)]:
    cutoff=2*(1+F(1,3)-a)
    assert cutoff>=F(2,3)
    assert 1+F(1,3)-a-cutoff/2==0
    assert 1+F(1,3)-a-(cutoff+F(1,500))/2<0
m=191;h=162
for include in (False,True):
    a,b=-17,91
    n=list(range(a+1,b+int(include)))
    actual=Counter((-h*(z-1))%m for z in n)
    actual.subtract(((-h*z)%m for z in n))
    want=Counter({(-h*a)%m:1})
    want.subtract([(-h*(b-1+int(include)))%m])
    assert actual==want
print('PASS: exact rational derivative identity, transition exponents and distinct sharp atoms')
