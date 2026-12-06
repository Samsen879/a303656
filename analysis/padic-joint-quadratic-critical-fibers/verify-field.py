from collections import Counter
from itertools import product
p=11
fs=(lambda x,y:(x*x,x*y),lambda x,y:(x*x,y*y),lambda x,y:(x*x+2*y*y,2*x*y))
expected=((65,0,55,0,1),(85,1,10,25,0),(60,1,60,0,0))
for F,e in zip(fs,expected):
 A=Counter(tuple(z%p for z in F(x,y)) for x,y in product(range(p),repeat=2))
 S=Counter(A[k] for k in product(range(p),repeat=2))
 assert tuple(S[k] for k in (0,1,2,4,11))==e
assert A[1,1]==0 and A[1,2]==2 and tuple(z%p for z in fs[-1](4,3))==(1,2)
print('all 363 joint targets and marginal trap verified')
