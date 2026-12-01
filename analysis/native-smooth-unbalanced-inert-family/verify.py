from itertools import combinations
from math import gcd, isqrt, prod
D=10**12
W,a=695533608,644012603
s,t=3**10+5**8,3**12+5**8
sets=[(5279,6947,27271),(5303,6959,27103)]
u,v=map(prod,sets)
assert (u,v)==(1000115191723,1000197647431)
assert gcd(u,v)==gcd(u*v,W)==1
for ps in sets:
    m=prod(ps)
    assert D<m<=2*D and max(ps)**2<m
    for p in ps:
        assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    assert D**31<ps[0]**100<=D**32 and D**32<ps[1]**100<=D**33
    for k in range(4):
        for sub in combinations(ps,k):
            x=prod(sub)
            assert x**5<m**2 or x**5>m**3
period=W*u*v
z=sum(b*(period//q)*pow(period//q,-1,q) for b,q in [(a,W),(s,u),(t,v)])%period
assert (z,period)==(79437732488646653921067867092651,695751213980961072501899526205704)
print("Literal smooth-but-unbalanced inert pair and exact physical CRT verified.")
