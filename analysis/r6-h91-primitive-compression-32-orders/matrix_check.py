from itertools import product
from math import prod
covers=(4032675,4928825,2475,1774377)
D=tuple(3**a*5**b*11**c*17923**d for a,b,c,d in product(range(3),range(3),range(2),range(2)))
remaining={n for n in D if all(m%n for m in covers)}
assert len(set(D))==36 and len(remaining)==4
assert remaining=={3**a*5**b*11*17923 for a,b in product((1,2),repeat=2)}
print(sorted(remaining))
