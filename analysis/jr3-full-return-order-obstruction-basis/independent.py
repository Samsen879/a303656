from math import gcd
roles = (
 ((106, (56, 49)), (89, (32, 56))),
 ((48921, (48645, 275)),),
 ((27, (1, 25)), (297, (21, 275)), (141, (42, 98))),
)
from itertools import product
from math import lcm
pairs=[]
for selected in product(*roles):
    for phases in product(*(a for _,a in selected)):
        hs=[h for h,_ in selected]
        if all((phases[i]-phases[j])%gcd(hs[i],hs[j])==0 for i in range(3) for j in range(i)):
            pairs.append(tuple(zip(hs,phases)))
basis=(423,709,1551,4717,11891)
for k in range(1,25001):
    direct=any(all(e%gcd(k,h)==0 for h,e in route) for route in pairs)
    assert direct == (not any(k%n==0 for n in basis)),k
assert all(n%other for n in basis for other in basis if n!=other)
print('25,000 order controls; half-row compatibility agrees with the minimal basis')
