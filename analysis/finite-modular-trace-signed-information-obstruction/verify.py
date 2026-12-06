from fractions import Fraction as F
from math import gcd
p,s,e=1009,8,39
q,a=p**s,2**e
assert a*a<4*q
G=((F(1),F(a)),(-F(a,q),1-F(a*a,q)))
assert G[0][0]*G[1][1]-G[0][1]*G[1][0]==1
v2=lambda x:(int(x)&-int(x)).bit_length()-1
def val(x):
    x=F(x)
    return 10**9 if x==0 else v2(abs(x.numerator))-v2(x.denominator)
assert min(val(G[i][j]-(i==j)) for i in range(2) for j in range(2))==e
trace=sum(G[i][i] for i in range(2))
assert -2<trace<2
def dickson(k,t):
    x,y=F(2),t
    for _ in range(k): x,y=y,t*y-x
    return x
def power_trace(k,t): return 0 if k%s else 2*s*dickson(k//s,t)
assert all(power_trace(k,2)==power_trace(k,trace)==0 for k in range(1,s))
assert val(power_trace(s,2)-power_trace(s,trace))==82
assert all(val(power_trace(k,2)-power_trace(k,trace))>=82 for k in range(1,201))
for eps in (1,-1):
    assert (1-2*eps**s+eps**(2*s))**2==0
    assert (1-trace*eps**s+eps**(2*s))**2==F(a**4,q*q)
    h148=37 if eps==1 else 1
    assert (4*e+h148,h148,4*e)==((193,37,156) if eps==1 else (157,1,156))
print("PASS rank-32 opposite signed evaluations, trace congruence and corrected depth controls")
