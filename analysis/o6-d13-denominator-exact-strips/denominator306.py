from fractions import Fraction as Fr
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from sys import argv

path = Path(argv[1])
prefix, marker, _ = path.read_text().partition("\nmods = (32,13,73,53)\n")
assert marker
old = {}
exec(compile(prefix,str(path),"exec"),old)
for name in "A B C S d e F E I G L H V R packets exact row".split():
    globals()[name] = old[name]

P,Q = F[-2:]
f,g = 919,123343105382171675857
assert packets.count((f*g,1)) == 1
rest = [v for v in packets if v != (f*g,1)]

def products(block):
    out = [1]
    for v,t in block:
        out = [x*v**j for j in range(t+1) for x in out]
    return out

X,Y = products(rest[:16]),sorted(products(rest[16:]))
a = exact(G,Q)*P*73*f*X[2729]*Y[56484]
b = exact(A,a)
assert sha256(format(a,"x").encode()).hexdigest() == (
 "1d1ff6baa81f587350b4f9854538cd85cf5afeeab13105ad605579b7c40095ae")
N = 3**69768-1
assert 2*A == 3**22610*N
assert all(A%p==0 and A%(p*p) for p in (P,Q))

Z = {13:5,3:1,32:1,P*P:1,Q*Q:1,
     73**2:20,1181**2:102,29**2:3,5501**2:716,53**2:10,
     7:2,11:1,19:1,23:1,31:1,101399:1}

def crt(word):
    m = prod(word)
    z = sum(r*(m//q)*pow(m//q,-1,q) for q,r in word.items())%m
    return z,m

z,M = crt(Z)
assert M == 1803009607564004009660045657315713346697882364807811020484767968
v0 = 101*M+1
mid = Fr(L+H,2*a)

def centered(z,m):
    return z+m*((mid*v0-z+Fr(m,2))//m)

u0 = centered(z,M)
assert sha256(str(u0).encode()).hexdigest() == (
 "eaa4398ad8855cb1c1b16234d21192c61deeaae566cc5e46e913f5e8e375d5b7")
assert gcd(u0,v0)==gcd(u0,N)==gcd(v0,N)==1
assert gcd(u0,b)==gcd(v0,a)==1

def res(x,m):
    return x.numerator*pow(x.denominator,-1,m)%m

def geometry(lam):
    aa,bb = a*lam,b/lam
    x = Fr(3*bb+2*e-13*(3*aa+2*d),26)
    y = Fr(-2*bb+3*e-13*(-2*aa+3*d),26)
    U = B+2*(x*x+y*y)
    t,v = 2*x+3*aa+2*d,2*y-2*aa+3*d
    assert (3*t-2*v,2*t+3*v)==(bb,e) and aa*bb==A and d*e==S
    norms = (x*x+y*y,(x+3*aa)**2+(y-2*aa)**2,
             (x+2*d)**2+(y+3*d)**2,
             (x+3*aa+2*d)**2+(y-2*aa+3*d)**2)
    assert tuple(2*w for w in norms)==(U-B,U-C,U+C,U+B)
    assert 26*U==169*aa*aa+bb*bb+R and L<=aa<=H and B<U<=V
    assert (res(bb,13),res(U,64),res(U,3))==(8*e%13,27,2)
    assert all(row(res(U,p*p),j,p) for j,p in enumerate(F,1))
    assert all((res(U,p)**2-pow(3,t,p))%p for p in I for t in E)
    return U,bb

U0,bb0 = geometry(Fr(u0,v0))
assert bb0.denominator>1
assert tuple(res(U0,p**3) for p in (P,Q)) == (
    862407745220577013,64495920930256815049)

fixed = {q:r for q,r in Z.items() if q not in (P*P,Q*Q)}
signs = list(product((1,-1),repeat=2))

def branch(eps,k):
    word = fixed | {p**k:s*u0*pow(v0,-1,p**k)%p**k
                    for p,s in zip((P,Q),eps)}
    return crt(word)

def k_range(z,m,v):
    lower = -(-(L*v-a*v*z)//(a*m))
    upper = (H*v-a*v*z)//(a*m)
    return range(lower,upper+1)

T = 2**18
for eps,expected in zip(signs,(102852,102900,102695,102869)):
    z2,m2 = branch(eps,2)
    assert m2==M and len(k_range(z2,m2,1))==3015499367300
    us = centered(z2,M)
    assert gcd(us,v0)==1
    step = -M*pow(us,-1,v0)%v0
    r = (-T*step)%v0
    units = 0
    for _ in range(-T,T+1):
        v = r or v0
        if gcd(v,M)==1:
            units += 1
            assert pow(3,69768,v) != 1%v
        r += step
        if r>=v0:
            r-=v0
    assert units==expected
    print("determinant strip",eps,units,0)

bound = 65536
flags = bytearray(b"\1")*(bound+1)
flags[:2] = b"\0\0"
for p in range(2,isqrt(bound)+1):
    if flags[p]:
        flags[p*p::p] = b"\0"*((bound-p*p)//p+1)
denominators = [1]
for p in range(2,bound+1):
    if flags[p] and M%p and pow(3,69768,p)==1 and a%p==0:
        before = tuple(denominators)
        power = p
        while power<=bound and a%power==0:
            denominators.extend(power*v for v in before if power*v<=bound)
            power *= p
assert (len(denominators),max(denominators),sum(denominators))==(51,64265,912537)

num_at_one = []
for eps,expected in zip(signs,((542737,499213),(542737,499236),
                               (542734,499224),(542734,499222))):
    z3,m3 = branch(eps,3)
    assert m3==M*P*Q
    total = reduced = 0
    for v in denominators:
        ks = k_range(z3,m3,v)
        total += len(ks)
        for j in ks:
            u = z3*v+m3*j
            if v==1:
                num_at_one.append((eps,u))
            if gcd(u,v)==1:
                reduced += 1
                assert pow(3,69768,u)!=1%u
    assert (total,reduced)==expected
    print("ordinary height",eps,total,reduced,0)

[(eps,w)] = num_at_one
assert eps==(1,-1) and gcd(w,b)==gcd(w,N)==1
Uw,bbw = geometry(Fr(w))
assert bbw.denominator==w
assert all(res(Uw,p**3)==res(U0,p**3) for p in (P,Q))
assert [10000*(25+U*U)//(25+B*B) for U in (U0,Uw)] == [13749,16908]
print("support obstruction, rational control, and unsupported numerator verified")
