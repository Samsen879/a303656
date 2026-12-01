from fractions import Fraction as F
from math import gcd, isqrt, lcm

def gm(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def gn(z):
    return z[0]**2+z[1]**2

def divide(z,w):
    a,b = gm(z,(w[0],-w[1]))
    q,r = divmod(a,gn(w))
    s,t = divmod(b,gn(w))
    assert r == t == 0
    return q,s

def ggcd(z,w):
    while w != (0,0):
        a,b = gm(z,(w[0],-w[1]))
        D = gn(w)
        q = (2*a+D)//(2*D),(2*b+D)//(2*D)
        u,v = gm(q,w)
        z,w = w,(z[0]-u,z[1]-v)
    return z

def integral_gauss(C,x,y):
    x,y = F(x),F(y)
    D = lcm(x.denominator,y.denominator)
    A,B = int(D*x),int(D*y)
    assert A*A+B*B == C*D*D and gcd(A,B,D) == 1 and D%2 == 1
    h = ggcd((A,B),(D,0))
    assert gn(h) == D
    G = divide((A,B),gm(h,h))
    assert gn(G) == C
    return G,D

def pm(C,a,b):
    x,y = a
    u,v = b
    return x*u+C*y*v,x*v+y*u

def seed(C,B):
    assert C%2 == 1 and B%2 == 0 and B > 0
    r = (C+B*B+1)//2
    L = (r-1)**2+B*B
    assert r*r-C == L and (r-1)**2 < L < r*r
    return r,1,L

def to_conic(C,h,G):
    r,s,L = h
    a,b = G
    assert r*r-C*s*s == L and a*a-C*b*b == -1
    A,B = pm(C,(r,s),G)
    x,y = F(A)/B,F(1)/B
    assert x*x+L*y*y == C
    return x,y

def from_conic(C,h,point):
    r,s,L = h
    x,y = point
    assert x*x+L*y*y == C and y
    a,b = pm(C,(x,F(1)),(r,-s))
    a,b = a/(L*y),b/(L*y)
    assert a*a-C*b*b == -1
    return a,b

def negative_to_positive(C,c,A,Z,W):
    N = C-c*c
    assert A*A-C*Z*Z == -W*W and gcd(A,Z,W) == 1
    if (A+c*Z)%N == 0:
        A = -A
    V = A+c*Z
    U = c*V+N*Z
    assert U*U-C*V*V == N*W*W and gcd(U,V,W) == 1
    return U,V,W

def positive_to_negative(C,c,U,V,W):
    N = C-c*c
    assert U*U-C*V*V == N*W*W and gcd(U,V,W) == 1
    assert gcd(V,N) == 1
    if (U-c*V)%N:
        U = -U
    Z,r = divmod(U-c*V,N)
    assert r == 0
    A = V-c*Z
    assert A*A-C*Z*Z == -W*W and gcd(A,Z,W) == 1
    return A,Z,W

def period(C):
    a0 = isqrt(C)
    assert a0*a0 < C
    a,u,Q = a0,0,1
    out = []
    while True:
        u = a*Q-u
        Q,r = divmod(C-u*u,Q)
        assert r == 0 and Q > 0
        a = (a0+u)//Q
        out.append(a)
        if a == 2*a0:
            return out

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c = 2370
N = C-c*c
assert r == 0 and C.bit_length() == 832 and isqrt(C)**2 != C
u,a = N,pow(2,(N-1)//4,N)
assert (a*a+1)%N == 0
while a*a > N:
    u,a = a,u%a
b = isqrt(N-a*a)
assert a*a+b*b == N and gcd(a,b) == 1
L0,L1 = seed(C,b)[2],seed(C,c)[2]
assert (L0.bit_length(),L1.bit_length()) == (1663,1662)
assert gcd(L0,C) == gcd(L1,C) == 1 and gcd(L0,L1) == 8
assert all(isqrt(L//8)**2 != L//8 for L in (L0,L1))

M = 153
x,y = F(141,17),F(156,17)
assert x*x+y*y == M
G = x/y,1/y
R,S = seed(M,4),seed(M,6)
H = from_conic(M,R,to_conic(M,R,G))
assert from_conic(M,S,to_conic(M,S,H)) == G
coords,D = integral_gauss(M,G[0]/G[1],1/G[1])
assert D == 17 and sorted(map(abs,coords)) == [3,12]

assert all(269%d for d in range(2,isqrt(269)+1))
assert 305 == 17**2+4**2 and 305-6**2 == 269
U,V,W = negative_to_positive(305,6,4,1,17)
assert (U,V,W) == (329,10,17)
assert positive_to_negative(305,6,U,V,W) == (4,1,17)
assert period(305) == [2,6,2,34]
assert negative_to_positive(41,6,32,5,1) == (397,62,1)
assert positive_to_negative(41,6,397,62,1) == (32,5,1)

assert 21%7 == 0 and 21%49 != 0
assert seed(21,2) == (13,1,148)
print("literal seeds and all source-switch controls passed")
