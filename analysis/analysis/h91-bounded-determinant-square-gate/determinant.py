from hashlib import sha256
from math import gcd, isqrt
from runpy import run_path
from sys import argv

f = run_path(argv[1])
E,S,BASE,pell,W = (f[k] for k in ("E","S","BASE","pell","W"))
assert sha256(repr((E,S,BASE)).encode("ascii")).hexdigest() == (
    "9b254a4e3e28856666a9993ff6d4da89c555ead21e78852a1a4f4af3fe936d31")

positive,negative = 1444608,325248
for p,z in ((128,0),(3,0),(5,3),(11,0),(53,40)):
    assert pell(S,p) == (1,0) and pell(E,p)[1] == z
    assert positive%p == negative%p == z

def mul(z,w):
    a,b = z
    c,d = w
    return a*c-b*d,a*d+b*c

def conj(z):
    return z[0],-z[1]

def norm(z):
    return z[0]**2+z[1]**2

def ggcd(z,w):
    while w != (0,0):
        n = norm(w)
        a,b = mul(z,conj(w))
        q = ((2*a+n)//(2*n),(2*b+n)//(2*n))
        a,b = mul(q,w)
        z,w = w,(z[0]-a,z[1]-b)
    return z

def integer_pair(z,D,J):
    T = 50*z*z+9
    R = 11*D-T
    assert T < 11*D and 2*D <= T and J*J+1 == D*R
    bottom = conj(ggcd((D,0),(J,-1)))
    assert norm(bottom) == D and gcd(*bottom) == 1
    a,b = mul(bottom,(J,-1))
    assert a%D == b%D == 0
    r,s = a//D,b//D
    u,v = bottom
    assert r*v-s*u == 1 and r*u+s*v == J
    a,b,c = 11*u*u-r*r,11*u*v-r*s,11*v*v-s*s
    assert a*c-b*b == -11 and a+c == T
    assert (a%5==c%5==2 and b%5==0) == (D%5==2 and J%5==0)
    G = (a-c,2*b)
    assert norm(G) == 25*W(z)
    for q in ((5,0),(3,4),(3,-4)):
        a,b = mul(G,conj(q))
        if a%25 == b%25 == 0:
            answer = a//25,b//25
            assert norm(answer) == W(z)
            return answer,q
    raise AssertionError("missing Gaussian divisor of norm 25")

a,b = 19688492713153,6919190044510
assert W(positive) == a*a+b*b
result,q = integer_pair(positive,11450051110522,15728611349665)
assert q == (5,0)
print("matched-residue positive",positive,result)

result,q = integer_pair(4,89,123)
assert q != (5,0)
print("nonscalar 5-repair",result,q)

p = 15139
assert p%4 == 3 and all(p%d for d in range(2,isqrt(p)+1))
assert W(negative)%(p*p) == p*6083
print("matched-residue negative",negative,"valuation",p,1)
