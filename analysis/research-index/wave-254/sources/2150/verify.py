from fractions import Fraction as F

Y, Z = 10**6, 21*2**69
assert F(27,5)*F(15,2)*F(17,50)**11 < F(1,2500)
assert F(3,4)*F(49,50)**2 > F(18,25)
assert F(1,16)-F(3,840*50) > F(1,17)
assert F(1,16)-F(9,125*13) > F(1,18)
lower = F(18,25)/(64*17*52*18*15*Y**2*Z**2)
assert lower - F(1,2**220) > F(3,10**64)
from collections import Counter
R=216
nu=Counter((x*x+y*y)%R for x in range(R) for y in range(R))
labels=[3**c+5**d for c in range(12) for d in range(8)]
assert all(s%59 and s%71 for s in labels)
J=F(sum(nu[(179-s)%R] for s in labels),R*len(labels))
assert J==F(3,4) and J/(59*71)==F(3,16756)
print("Missing residue exact positive bound and native mixed contrast verified.")
