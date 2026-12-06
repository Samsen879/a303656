from itertools import permutations
from math import gcd, isqrt
import sys

B, G = (39480499,12484830), (7969,2520)
P = (1,356,49286,356,1)
j, n = 136817663614266234600099, 14859089425478202632110960
p, q, H = 199, 6367, 630432
M = 398053948983179311191600000
ONE, ZERO = (1,0), (0,0)
assert M % H == 0
assert all(all(r % d for d in range(2,isqrt(r)+1)) for r in (p,q))

def ring(m):
    def red(x,y):
        return (x % m,y % m) if m else (x,y)
    def add(a,b):
        return red(a[0]+b[0],a[1]+b[1])
    def mul(a,b):
        x,y = a
        u,v = b
        return red(x*u+10*y*v,x*v+y*u)
    return add,mul,red

def power(z,k,mul,one=ONE):
    w = one
    while k:
        if k & 1:
            w = mul(w,z)
        k //= 2
        if k:
            z = mul(z,z)
    return w

def support(a,b):
    g = gcd(a,b)
    while (h := gcd(a,g*g)) != g:
        g = h
    return g

def trim(N,H,C):
    d = support(H,N)
    x,y = power(C,H,ring(N*d)[1])
    g = gcd(N*d,x-1,y)
    return g//gcd(g,d)

def selected(N,K,U,Z):
    add,mul,_ = ring(N)
    value = ZERO
    for c in reversed(P):
        value = add(mul(value,Z),(c,0))
    N = support(N,gcd(N,*value))
    if N == 1:
        return 1,0
    L = support(K,N)
    R = N*L
    add,mul,red = ring(R)

    def product(f,g):
        c = [ZERO]*7
        for i,x in enumerate(f):
            for j,y in enumerate(g):
                c[i+j] = add(c[i+j],mul(x,y))
        for i in range(6,3,-1):
            for j,h in enumerate(P[:4]):
                c[i-4+j] = add(c[i-4+j],mul(c[i],(-h,0)))
        return tuple(c[:4])

    f = [(c,0) for c in P[1:]]
    for i in (2,1,0):
        f[i] = add(f[i],mul(Z,f[i+1]))
    x,y = ZERO
    for c in reversed(f):
        x,y = add(mul((x,y),Z),c)
    v = pow(x*x-10*y*y,-1,R)
    e = tuple(mul(c,red(v*x,-v*y)) for c in f)
    bases = [tuple((int(i==j),0) for i in range(4)) for j in range(4)]
    while (ee := product(e,e)) != e:
        e = product(ee,tuple(add(mul(x,(-2,0)),mul(y,(3,0)))
                              for x,y in zip(e,bases[0])))
    D = power(U,K,mul)
    assert D == power(Z,K,mul) and mul(D,red(D[0],-D[1])) == ONE
    v = red(D[0],-D[1])
    f = [mul(x,v) for x in power(bases[1],K,product,bases[0])]
    f[0] = add(f[0],(-1,0))
    f = list(product(e,f))
    f[0] = add(f[0],ONE)

    cols = [product(f,b) for b in bases]
    W = ZERO
    for s in permutations(range(4)):
        inversions = sum(s[i]>s[j] for i in range(4) for j in range(i+1,4))
        term = ((-1)**inversions,0)
        for i in range(4):
            term = mul(term,cols[i][s[i]])
        W = add(W,term)
    assert mul(W,red(W[0],-W[1])) == ONE and W[1] % L == 0
    return N,W[1]//L

for r,o,divisors in ((p,99,(3,11)),(q,6368,(2,199))):
    def rec(k,s):
        return power(B,k,ring(r**s)[1])
    assert rec(o,1)==ONE and all(rec(o//d,1)!=ONE for d in divisors)
    assert rec(o,2)!=ONE

N = (p*q)**3
R = N*p
_,mul,_ = ring(R)
A = mul(G,(pow(31,-1,R),0))
b = n % (16*(p*q)**2)
t = (n-b)//((p*q)**2)
K = H//gcd(H,2*t)
assert (b,t,K) == (7030156719376,9255850767456,6567)
assert K%p == 0 and K%q != 0
C = power(B,(p*q)**2,mul)
U = mul(power(A,2*j,mul),power(B,2*b,mul))
Z = mul(power(A,2*j,mul),power(B,2*n,mul))
assert Z == mul(U,power(C,2*t,mul))
assert trim(N,H,B) == p*q and trim(N,H,C) == N
assert selected(N,K,U,Z) == (N,138980318726060908)
assert gcd(N,138980318726060908) == (p*q)**2
assert [(Z[0]+s*Z[1])%p for s in (36887,-36887)] == [32,56]
_,v = mul(power(G,j,mul),power(B,n,mul))
d = pow(31,2*j,R)
F = 4*v**4+36*d*v*v+125*d*d
assert gcd(N,F) == (p*q)**2
assert [F//(r*r)%r for r in (p,q)] == [172,4441]
print("PASS native common-address projector")

if "--orders" in sys.argv:
    h = 19701
    exact = ring(0)[1]
    N0,rem = divmod(power(B,h,exact)[1],power(B,h//11,exact)[1])
    assert rem == 0 and N0.bit_length() == 469863
    for r in (2,3,5,11,23,31):
        while N0 % r == 0:
            N0 //= r
    mul = ring(N0)[1]
    A = mul(G,(pow(31,-1,N0),0))
    _,v = mul(power(A,j,mul),power(B,n%(2*h),mul))
    assert gcd(N0,4*v**4+36*v*v+125) == p*p
    print("PASS native order operand")
