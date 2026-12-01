from fractions import Fraction as Q
from math import gcd
W,a=695533608,644012603
s,t=3**10+5**8,3**12+5**8
assert t-s==2**3*3**10
assert gcd(a-s,W)==gcd(a-t,W)==gcd(a-s,t-s)==1
f=lambda x,y: Q(17,20)*(x+y)+Q(1,4)*max(x,y)
assert f(Q(431,1000),Q(573,1000))==Q(19933,20000)
k=Q(1,400)
assert max(1-k,f(Q(431,1000),Q(573,1000))+k/2)<Q(998,1000)
assert f(Q(370,1000),Q(640,1000))>1
print("Verified native cell and both exact exponent regimes.")
