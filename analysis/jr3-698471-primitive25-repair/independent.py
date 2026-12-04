from itertools import product
from math import gcd, prod
s2=((211,106,56),(179,89,32))
s6=((97843,48921,48645),(23,12,4),(107,27,18),(65967792067,32983896033,13230173604),(932651,466325,354407))
s10=((107,27,1),(1187,297,21),(283,141,42))
bases=((423,1551,4717,19143,5298357,69825447399),(423,1551,4717,95715,26491785,349127236995))
axes=[(1,2,4,8),(1,3,9,27,81,243),(1,5,25,125),*((1,p) for p in (11,23,47,53,89,709,811,698471))]
count=0
for ends,b in zip((4,5),bases):
    valid=[]
    for r in product(s2,s6[:ends],s10):
        if len({p for p,h,a in r})!=3:continue
        hs=[h for p,h,a in r]
        for o in product(*[(a,(-1-a)%h) for p,h,a in r]):
            if all((o[i]-o[j])%gcd(hs[i],hs[j])==0 for i in range(3) for j in range(i)):
                valid.append(list(zip(hs,o)))
    for powers in product(*axes):
        k=prod(powers)
        got=any(all(a%gcd(k,h)==0 for h,a in route) for route in valid)
        assert got==all(k%d for d in b),k
        count+=1
print(count,"direct CRT controls across the two finite panels; both exterior and 5-primary cases checked.")
