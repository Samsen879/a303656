from fractions import Fraction as Q
from math import gcd

q=108
s,t,h=21601,4,38961
assert s%216==1 and h%216==81 and gcd(s,q)==1
A=s*s+t*t
X=Q(293*A,4)
Z=X-12+Q(36,A)
c,e=(-17*s-3)//2,-34
assert s*e-t*c==6 and c%2==e%2==0
m=A+c*c+e*e-12
assert m==34179236461 and m%216==181
assert (s-e)**2+(t+c)**2==m
assert (s+e)**2+(t-c)**2==m+24
assert m>Z and (m-Z)**3<X*X
assert [v for v in range(27) if (A+v*v+(6+4*v)**2-4)%27==0]==[4,17]
assert len([v for v in range(q) if v%2==0 and v%27 in (4,17)])==4
F=Q(17,2)
assert F*F==Q(1,A)*(Z+12-A)-Q(36,A*A)
turn=F*Q(h,q)
base=turn.numerator//turn.denominator
assert turn%1==Q(3,8)
l,u=[Q(q,h)*(base+r) for r in (Q(4,5),Q(9,10))]
left,right=A*(l*l-F*F),A*(u*u-F*F)
assert 0<left**3<X*X<right**3
cb=Q(s-3,2)
phase=Q(h,q)*(cb/s-cb+Q(24,s*A))
assert 0<phase%1<Q(1,4)
print('PASS original m and m+24, both endpoints and strictly negative real paired term')
