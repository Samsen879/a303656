"""Check scalar G6 and both mixed divisibility statements with modular powers."""

from math import gcd

g=gcd(9**729-1,25**729-1)
assert g==13431978358904
a,b=1,0
for _ in range(12):
    a,b=a-2*b,a+b
a,b=729*a,729*b
assert (a,b)==(239841,-335340)
assert gcd(g,9*25)==1
for u in (b,-b):
    assert pow(9,a,g)*pow(25,u,g)%g==pow(9,-2*u,g)*pow(25,a,g)%g==1
print("Scalar G6=13431978358904 divides both mixed pairs; mixed equality remains blocked")
