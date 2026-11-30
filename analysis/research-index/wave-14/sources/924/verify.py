from fractions import Fraction as F
from math import isqrt

P = 103*127*131*151
D = 24*P
C,U,W = 20186395111860173428050,696150,156026934144900
K = C-U*((P+1)//2)
assert C%10==0 and C-K-U>2 and 2*U<C-2 and 4*(U+W)<C
assert 2*9**10<10**10
assert D==6210126264 and 5**17<250*D<5**18
allowed = {(s-j)%250 for s in (82,168) for j in range(-11,13)}
assert allowed==set(range(70,94)) | set(range(156,180))

# Certify the circular-gap bound without floating point.
lo = F(14142135623730950488,10**19)
hi = lo+F(1,10**19)
assert lo*lo<2<hi*hi
arc = []
for t in range(32):
    a,b = t*lo,t*hi
    q = a//1
    assert b//1==q
    arc.append((a-q,b-q))
arc.sort()
assert all(a[1]<b[0] for a,b in zip(arc,arc[1:]))
gap = max([b[1]-a[0] for a,b in zip(arc,arc[1:])]
          + [1+arc[0][1]-arc[-1][0]])
assert gap<F(1,20)

# One smaller actual comparison. G=72 and D=24.
C,K,U,W = 2928,2422,6,12
G,D = 72,24
h = 5**(C//2)
H,h1,h2 = 3**C+5**C,3**(K+U)+5**U,3**K+5**(U+W)
R,T = H-h1,h1-h2
E = R-h*h
N = 3**K*(3**U-1)
J = 5**(U+W)-5**U
assert E>0 and T==N-J and T%G==R%G==0
assert (R//G)%625==0 and (R//G)%3125!=0
assert (T//G)%5 and (T//G)%2
assert 2*(N*E+J*h*h)<h**3  # D*(x0-x) < 1

z = isqrt(2*N*N)
a = (z%(250*D*h))//h
q0,b = divmod(z//h,D)
assert (a,b)==(3768,0)
decrement = T*T < 4*G*R*q0*q0
q = (a//D-decrement)%250
oracle = isqrt(T*T//(4*G*R))
assert oracle==q0-decrement and (q,decrement)==(157,False)
s = [oracle+j for j in range(-11,13) if (oracle+j)%250 in (82,168)]
assert s==[oracle+11]
assert 4*G*R*(s[0]-12)**2<T*T<4*G*R*(s[0]+12)**2
print(a,q,decrement,s[0]-oracle)  # 3768 157 False 11
