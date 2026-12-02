from math import gcd
P,Q,A,L,R,M=1697953,13,1,5659,6491,281
h=398604
assert M*P+h==Q*A*L*R and gcd(M,A)==1
from itertools import product
for m,qa,h in ((281,13,398604),(17,15,10),(9,35,18)):
  assert gcd(m,qa)==1
  for d in range(1,41):
    g=gcd(d,qa)
    for lr in range(1,2*m*d+1):
      direct=(qa*lr-h)%(m*d)==0
      reduced=h%g==0 and ((qa//g)*lr-h//g)%(m*(d//g))==0
      assert direct==reduced
    assert gcd(qa//g,m*(d//g))==1
for c in (5,7,11,13):
  q=4*c
  chi4=lambda a: 1 if a%4==1 else -1
  units=[a for a in range(q) if gcd(a,q)==1]
  assert sum(map(chi4,units))==0
  for k in units:
    assert not sum(chi4(a) for a,b in product(units,repeat=2) if a*b%q==k)
print("Native exact product, divided Type I congruence and low-mod signed control")
