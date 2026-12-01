from fractions import Fraction as F
from math import gcd, prod, lcm
W,a=695533608,644012603
s,t=3**6+5**2,3**10+5**12
g=67*4339
u,v=23,47
lo,hi=96285579424425202,533443410198489563
assert (t-s)//g==840 and (t-s)%g==0
delta=(t-s)//g
d=gcd(W,g)
assert (a-s)%d==0
w=W//d
rho=((a-s)//d)*pow(g//d,-1,w)%w
def crt(conditions):
    P=prod(q for _,q in conditions)
    r=sum(b*(P//q)*pow(P//q,-1,q) for b,q in conditions)%P
    return r,P
assert gcd(u*v,w)==gcd(u*v,delta)==gcd(u,v)==1
r,L=crt([(rho,w),(0,u),(delta,v)])
assert (r,L)==(331204932097,751871830248)
def count(r,P,lo,hi):
    return (hi-r)//P-(lo-r)//P
nums=[s+g*(r+z*L) for z in range(20) if lo<s+g*(r+z*L)<=hi]
assert len(nums)==3
assert [gcd((n-s)//g,delta) for n in nums]==[1,5,1]
total=0
for m in range(16):
    ps=[p for j,p in enumerate([2,3,5,7]) if m>>j&1]
    k=prod(ps)
    dk=gcd(k,w)
    if rho%dk:continue
    wk=w//dk
    rhok=(rho//dk)*pow(k//dk,-1,wk)%wk
    y,S=crt([(rhok,wk),(0,u),(delta//k,v)])
    total+=(-1)**len(ps)*count(s+g*k*y,g*k*S,lo,hi)
assert total==2
assert F(17,20)*F(1003,1000)+F(573,4000)==F(9958,10000)
print("Exact unbalanced endpoint and determinant Möbius control verified.")
