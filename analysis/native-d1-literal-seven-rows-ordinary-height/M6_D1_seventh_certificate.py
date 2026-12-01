"""Self-contained original M6 D=1 witness: Python 3 standard library, no input files."""
from functools import cache
from math import gcd,prod,isqrt
import hashlib
@cache
def phi(n):
 x=3**n-1
 for j in range(1,n):
  if n%j==0:x,r=divmod(x,phi(j));assert r==0
 return x
def aur(n,s):return gcd(phi(n),3**(n//6)+1+s*3**((n//6+1)//2))
J=(3,12,18,19,24,27,38,51,72,76,108,136,152,153,171,342,408,513,612,646,684,969,1368,1836,2052,2907,3672,7752,8721,23256)
G=((918,1),(1026,-1),(5814,-1),(17442,1))
a=2*3**21088*956353*18445783*prod(phi(j) for j in J)*prod(aur(j,s) for j,s in G)
d,r=divmod(23676985187207678801*prod(phi(j) for j in (272,304,816,2448,2736,8208,139536)),1155979998277555969873265235621575441);assert r==0
B,C=3**92378,3**22610
assert a>0 and d>0
b,r=divmod((B-C)//2,a);assert r==0 and b>0
e,r=divmod((B+C)//2,d);assert r==0 and e>0
assert (a-b)%2==(d-e)%2==0
U,r=divmod(a*a+b*b+d*d+e*e,2);assert r==0
n=25+U*U;H=25+B*B
assert H<n<=2*H and B<U<=isqrt(2*B*B+25)
assert (U%64,U%3)==(27,2)
R,r=divmod(b*b+d*d-a*a-e*e,2);assert r==0
assert R*R+(b*e-a*d)**2==U*U-B*B
assert R*R+(b*e+a*d)**2==U*U-C*C
F=(73,1181,29,5501,53,956353,5301533)
E=(20748,45220,13260,184756,15708,20020,12540)
I=(7,11,19,23,31,101399);assert all(p>1 and all(p%r for r in range(2,isqrt(p)+1)) for p in F+I)
K=[U*U-3**x for x in E];assert min(K)>0
for j,p in enumerate(F,1):
 for i,z in enumerate(K,1):
  bit=(i&j).bit_count()%2
  assert (z%p==0)==bool(bit) and (not bit or z%(p*p)!=0)
assert all(z%p for p in I for z in K)
print('PASS: original M6 D=1, ordinary height, both heads, both Gaussian identities, seven physical rows, all42 inert')
print('floor(10^12*n/H) =',10**12*n//H)
print('U mod 2^32 =',U%2**32)
print('SHA256(hex(U)) =',hashlib.sha256(format(U,'x').encode()).hexdigest())
