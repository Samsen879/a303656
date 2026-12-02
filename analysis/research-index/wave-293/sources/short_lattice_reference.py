from math import gcd, prod, isqrt
from pathlib import Path
import re
E,S = map(int,re.findall('"([0-9]+)"',Path(__file__).with_name("frozen.inc").read_text()))
g = gcd(E,S)
B = S//g
assert g==600836544 and B.bit_length()==772 and gcd(E//g,B)==1
sq = lambda v:sum(a*a for a in v)
u,v=(8,54*(E%S)),(0,54*S)
while True:
    if sq(v)<sq(u):u,v=v,u
    quotient=(2*sum(a*b for a,b in zip(u,v))+sq(u))//(2*sq(u))
    if not quotient:break
    v=tuple(b-quotient*a for a,b in zip(u,v))
x,y = u
a,b=x//8,y//54
assert a and a*8==x and b*54==y and b%g==0 and (a*E-b)%(g*B)==0
assert (abs(a).bit_length(),abs(b).bit_length())==(402,396)
assert 2*max(abs(x),abs(y))+4<2**406
n=B
ps=[]
for p in range(2,17924):
    if n%p==0:
        assert all(p%q for q in range(2,isqrt(p)+1))
        ps.append(p)
        while n%p==0:n//=p
assert n==1 and len(ps)==93
phi=B//prod(ps)*prod(p-1 for p in ps)
assert 7*phi>2**772
print("PASS weighted native lattice, exact congruence and support norm bit comparison")
