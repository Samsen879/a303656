"""Rational exponents of the short-width moving-strip proof."""
from fractions import Fraction as F
u,v,n=F(7,30),F(1,6),F(1,2)
ell_u,ell_v=F(2,5),-1
assert (u+v)*F(2,3)-n/3==F(1,10)
assert (ell_u+ell_v)*F(2,3)==-F(2,5)
assert 2*v-n-u==-F(2,5) and 2*ell_v-ell_u==-F(12,5)
assert F(1,2)+F(1,10)==F(3,5)
assert (F(2,3)+F(3,5),F(3,5)-1)==(F(19,15),-F(2,5))
assert F(4,3)-F(19,15)-F(2,5)*F(1,16)==F(1,24)
assert F(2,3)+F(1,24)==F(17,24)
for gamma in (F(1,24),F(1,16),F(1,6)-F(1,1000)):
    assert -F(2,5)+gamma*F(12,5)<0
    assert -F(1,10)+gamma*F(3,5)<0
print('PASS: exact rectangular admissibility, mask correction and 17/24 slice scale')
