"""Exact exponents for the signed main and hard-mask quadrature error."""
from fractions import Fraction as F

t = F(4,5)
p = F(47,80)
s = (t-p)/4
assert s==F(17,320)
assert 2*F(19,20)-t-2*p==-F(3,40)
assert (t+2*p-s)/2==F(123,128)
assert 2*F(23,20)-4*p==-F(1,20)
assert t-2*p-s==-F(137,320)
assert F(23,20)<2*p
print("signed band, meeting point and near-pair budget checked exactly")
