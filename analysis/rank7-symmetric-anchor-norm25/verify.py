from math import gcd, isqrt

def turn(v,h):
    q,r = divmod(sum(x*y for x,y in zip(v,h)),3)
    assert r == 0
    return tuple(x-2*q*y for x,y in zip(v,h))

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,
               441*39929)
assert rem == 0 and C.bit_length() == 832 and C%24 == 17
s = 2370
N = C-s*s
r = pow(2,(N-1)//4,N)
assert r*r%N == N-1
a,b = N,r
while b*b > N:
    a,b = b,a%b
v = (b,isqrt(N-b*b),s)
assert sum(x*x for x in v) == C and gcd(*v) == 1

u,z = 2370,-2370
M,delta = C-u*u,z-u
assert M == v[0]**2+v[1]**2 and gcd(*v[:2]) == gcd(M,C) == 1
assert delta == -4*3*5*79 and u%4 == 2 and M%8 == 5
assert M%3 == 2 and M%79 == 48 and pow(M,39,79) == 78
assert M%25 == 19 and [j for j in range(25) if (j*j-M)%25==0] == [12,13]
assert gcd(948,M) == 1 and (25*C).bit_length() == 837

for x,y,m,n,V in ((2371,20,10,71,-4740),(2375,4,5,154,-948)):
    D,M,B = x*x+y*y,x*x+y*y-u*u,V*y
    L = M*V-u*delta
    assert D%24 == 17 and gcd(D,B) == 1
    assert M == m*m+n*n and gcd(m,n) == 1 and pow(M,39,79) == 78
    assert u*V+delta == x*V and L%948 == B%948 == 0
    assert (L//948)**2-M*(B//948)**2 == 25*D
print('PASS native symmetric norm and both correction controls')
