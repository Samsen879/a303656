from fractions import Fraction as F
from math import gcd,isqrt
X,n=1728000,2506036
t,s=3**9+5**3,3**3+5
p,q=21433,17
m,k=29,36853
h=(t-s)//4
assert t==19808 and s==32
assert X<t*t and t**4<X**3 and s**4<X
assert X<n<=2*X and n%216==4
assert (n-t)%16==(n-s)%16==4
assert (n-t)//4==m*p and (n-s)//4==k*q
assert all(z%4==1 and all(z%d for d in range(2,isqrt(z)+1)) for z in (p,q))
assert X**69<p**100<=X**70 and X**19<q**100<=X**20
assert (m*p+h)%q==0 and gcd(m,k)==1
assert m==2**2+5**2 and k==58**2+183**2
assert all(gcd(w,35)==1 for w in (m*p,k*q))
ratio=F(9,2)*F(7,10)**2*F(12,100)**2/(F(30,100)*F(49,100)**3)
assert ratio==F(2160,2401)<F(95,100)**2
print("Exact native high-moving prime, both hard gates, and kernel subband inequality")
