from math import isqrt

p, M = 1009, 256
A = (0,1,681,545,869,391,607,689,126,884,900,981,991,686,169,759,557,911)
for scale, b in ((1,458),(11,188)):
    assert len({(scale*a*b+d)%p for a in A for d in (0,1,3,4)}) < 72
    assert pow(b,(p-1)//2,p) == p-1
assert p % 16 == 1 and p % 32 != 1 and pow(2,252,p) == p-1

# Coefficient ring (Z/256)[Z]/Phi_p.
def red(v):
    return [(x-v[-1])%M for x in v[:-1]]

def const(c):
    return [c%M]+[0]*(p-2)

def lin(x,y,a=1,b=1):
    return [(a*s+b*t)%M for s,t in zip(x,y)]

def mul(x,y):
    v = [0]*p
    ys = [(j,t) for j,t in enumerate(y) if t]
    for i,s in enumerate(x):
        if s:
            for j,t in ys:
                v[(i+j)%p] += s*t
    return red(v)

def raw(t):
    v = [0]*p
    for x in range(1,p):
        v[(x+t*pow(x,-1,p))%p] -= 1
    return red(v)

K,L = raw(303),raw(606)

def recover(n,v):
    # The pure tensor is reciprocal. The interior pair is +1/p,-1/p.
    a = 1+(-1)**n
    full = lin(v,const(a*pow(p,-n,M)))
    dual = lin(v,const(a*pow(p,n,M)))
    delta = p**(2*n)-1
    d = delta & -delta
    num = lin(full,dual,pow(p,2*n,M),-1)
    assert all(x%d == 0 for x in num)
    m = M//d
    got = [x//d*pow(delta//d,-1,m)%m for x in num]
    assert got == [x%m for x in v]
    if n == 2:
        assert dual != full
    return got

t1 = recover(1,lin(mul(K,L),const(0),pow(p,-1,M),0))
k2,l2 = [lin(mul(x,x),const(2*p),1,-1) for x in (K,L)]
t2 = recover(2,lin(mul(k2,l2),const(0),pow(p,-2,M),0))
num = lin(mul(t1,t1),t2,1,-1)
assert all(x%2 == 0 for x in num)
e2 = [(x%4)//2 for x in num]
diff = lin(K,L,1,-1)
assert e2 == [x%2 for x in mul(diff,diff)] and any(e2)
print("mod 2^8 paired traces: both signs excluded on pure control")

q,zeta = 10091,1024
assert all(q%n for n in range(2,isqrt(q)+1))
assert zeta != 1 and pow(zeta,p,q) == 1

def scalar_raw(t,sign=1):
    return -sum(pow(zeta,sign*(x+t*pow(x,-1,p))%p,q)
                for x in range(1,p))%q

k,l = scalar_raw(303),scalar_raw(606)
assert (k,l) == (scalar_raw(303,-1),scalar_raw(606,-1))
s1 = k*l*pow(p,-1,q)%q
s2 = ((k*k+l*l)*pow(p,-1,q)-2)%q
pure = [1,(-s1)%q,s2,(-s1)%q,1]
mixed = [0]*7
for j,a in enumerate(pure):
    mixed[j] = (mixed[j]+a)%q
    mixed[j+2] = (mixed[j+2]-a*pow(p,-2,q))%q
star = [a*pow(mixed[-1],-1,q)%q for a in mixed[::-1]]

def rem(a,b):
    a = a[:]
    while a and len(a) >= len(b):
        c = a[-1]*pow(b[-1],-1,q)%q
        j = len(a)-len(b)
        for i,t in enumerate(b):
            a[i+j] = (a[i+j]-c*t)%q
        while a and a[-1] == 0:
            a.pop()
    return a

a,b = mixed,star
while b:
    a,b = b,rem(a,b)
got = [x*pow(a[-1],-1,q)%q for x in a]
assert got == pure
vals = [sum(c*eps**j for j,c in enumerate(got))%q for eps in (1,-1)]
assert vals == [5099,7235]
print("mod 10091 reciprocal gcd: pure signed residues", *vals)

