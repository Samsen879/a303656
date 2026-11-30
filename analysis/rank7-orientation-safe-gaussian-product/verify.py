from itertools import combinations
from math import gcd, lcm
from hashlib import sha256

def norm(z):
    return z[0]**2 + z[1]**2

def mul(z, w, m=None):
    a,b = z
    c,d = w
    q = a*c-b*d, a*d+b*c
    return q if m is None else tuple(x%m for x in q)

def power(z, k, m=None):
    w = (1,0)
    while k:
        if k&1:
            w = mul(w,z,m)
        z = mul(z,z,m)
        k //= 2
    return w

def ggcd(z, w):
    while w != (0,0):
        a,b = z
        c,d = w
        m = norm(w)
        q = ((2*(a*c+b*d)+m)//(2*m),
             (2*(b*c-a*d)+m)//(2*m))
        x,y = mul(q,w)
        z,w = w,(a-x,b-y)
    return z

def prim(z):
    a,b = z
    g = gcd(a,b)
    return a//g,b//g

def weighted(Z, n):
    assert Z and all(norm(z)%2 and gcd(*z)==1 for z in Z)
    B = 1+max(norm(z).bit_length() for z in Z)
    P = (1,0)
    for j,z in enumerate(Z):
        P = mul(P,power(z,B**j))
    return tuple(x%n for x in prim(P))

def take(n, w):
    d = ggcd((n,0),power(w,n.bit_length(),n))
    Q,rem = divmod(n,norm(d))
    assert rem == 0
    return d,Q

Z = [(1,2),(2,1),(3,2)]
assert prim(mul(*Z[:2])) == (0,1)
for n,want in [(5**2*13*7**2,49),(5**2*13*7*23,161)]:
    d,Q = take(n,weighted(Z,n))
    assert Q == want and norm(d) == 5**2*13
    if Q == 49:
        assert norm(tuple(7*x for x in d)) == n
    else:
        assert Q%49 == 14 and Q%23 == 0
    print(n,d,Q)

W = 7986363
X,Y = 3**427,5**70
U,V = 3**113*(X-1),5**200*(Y-1)
C,rem = divmod(U+V+W,441*39929)
assert rem == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
k = lcm(427,70)//2
assert k == 2135
for a,b in list(combinations((U,V,W),2))+[(X,Y),(X*Y,1)]:
    assert gcd(a*b,C) == 1
    r = pow(a*pow(b,-1,C)%C,k,C)
    assert gcd(C,r*r+1) == 1 and take(C,(r,1))[1] == C

p,g = 29,2
assert pow(g,28,p)==1 and pow(g,14,p)!=1 and pow(g,4,p)!=1
r = pow(g,k,p)
assert r == 12 and (r*r+1)%p == 0 and (g*g+1)%p != 0
assert norm(take(p,(r,1))[0]) == p
print("five literal supports = 1; order-28 control =",r)
