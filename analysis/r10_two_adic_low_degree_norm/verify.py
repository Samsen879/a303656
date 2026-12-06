from math import prod
from fractions import Fraction as Q

def v2(n):
    n = Q(n)
    a, b = abs(n.numerator), n.denominator
    assert a
    return (a & -a).bit_length() - (b & -b).bit_length()

def odd_unit_mod4(n):
    n = Q(n) / Q(2)**v2(n)
    return (n.numerator * pow(n.denominator,-1,4))%4

for j,a in zip(range(-1,6),(1,2,1,2,4,8,16)):
    for u in range(1,128,4):
        assert odd_unit_mod4(Q(2)**j*u+a)==3
points=tuple(range(0,9,2))
denominators=tuple(prod(x-y for y in points if y!=x) for x in points)
assert denominators==(384,-96,64,-96,384)
assert max(map(v2,denominators))==7
x=6
t=(Q(x*(x-2)*(x-4),6))**2
assert t==64 and (t+2)%3==0 and (t+2)%9!=0
print("PASS: forbidden valuations, exact Lagrange losses, and degree-six local/global separation")
