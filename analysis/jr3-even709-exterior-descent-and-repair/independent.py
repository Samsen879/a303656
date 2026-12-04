from itertools import product
from math import gcd, prod
Q=698471
s2=((211,106,56),(179,89,32))
s6=((97843,48921,48645),(23,12,4),(107,27,18),(65967792067,32983896033,13230173604))
s10=((107,27,1),(1187,297,21),(283,141,42))
basis=(423,1551,4717,19143,5298357,69825447399)
valid=[]
for r in product(s2,s6,s10):
    if len({p for p,h,a in r})!=3:continue
    hs=[h for p,h,a in r]
    for ph in product(*[(a,(-1-a)%h) for p,h,a in r]):
        if all((ph[i]-ph[j])%gcd(hs[i],hs[j])==0 for i in range(3) for j in range(i)):
            valid.append(list(zip(hs,ph)))
axes=[(1,2,4,8),(1,3,9,27,81,243),*((1,p) for p in (11,23,47,53,89,709,Q))]
n=0
for powers in product(*axes):
    k=prod(powers)
    got=any(all(a%gcd(k,h)==0 for h,a in route) for route in valid)
    assert got==all(k%d for d in basis),k
    n+=1
assert n==3072
print('3072 direct scalar-CRT controls, including both statuses of the large exterior factor.')
