from functools import lru_cache
from math import gcd, isqrt, prod

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400
beta = 39480499,2496966

@lru_cache(None)
def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def mul(a,b,q):
    y,w = a
    z,v = b
    return (y*z+250*w*v)%q,(y*v+w*z)%q

def power(e,q,b=beta):
    a = (1,0)
    while e:
        if e&1:
            a = mul(a,b,q)
        b = mul(b,b,q)
        e //= 2
    return a

def t(k,q):
    y,w = power(R+M*k,q)
    Z = 2*y*w%q
    return (500*Z**4+180*Z*Z)%q

def chi(a,p):
    r = pow(a%p,(p-1)//2,p)
    return -1 if r==p-1 else r

def n(p):
    return p-chi(10,p)

def psi(d,x,p):
    a,b = 2%p,x%p
    for bit in bin(d)[2:]:
        ab = (a*b-x)%p
        if bit=="0":
            a,b = (a*a-2)%p,ab
        else:
            a,b = ab,(b*b-2)%p
    return a

def traces(p,o):
    if o==9:
        return {-58%p,-298%p}
    r = pow(41,(p+1)//4,p)
    return {(-178+20*r)%p,(-178-20*r)%p} if r*r%p==41%p else set()

def trace_hits(p,d,o):
    h = 2*power(4*R*d,p)[0]%p
    return {v for v in traces(p,o)
            if chi(v*v-4,p) in (0,chi(10,p)) and psi(d,v,p)==h}

def resultant(d,c):
    a,b = (2,0),(-178,20)
    u,v = 2,c
    for _ in range(1,d):
        x,y = b
        a,b = b,(-178*x+820*y-a[0],20*x-178*y-a[1])
        u,v = v,c*v-u
    x,y = b
    return abs((x-v)**2-41*y*y)

factors = (
    ((),()),
    ((307,),(821,)),
    ((37,1847,14699),(1307,22232963)),
    ((31,307,1145191),(23,353,821,128239)),
    ((18541,40018929061),(31181,814789,24827969)),
)
eligible = []
for d,table in enumerate(factors,1):
    hits = set()
    for c,L in zip((-58,-298),table):
        r = resultant(d,c)
        for p in (2,5):
            while r%p==0:
                r //= p
        assert r==prod(L) and len(set(L))==len(L)
        assert all(prime(p) for p in L)
        hits.update(p for p in L if p%4==3 and n(p)%d==0)
    eligible.append(sorted(hits))
assert eligible==[[],[307],[1847,14699],[23],[]]

for p,d in ((307,1),(1847,1),(14699,7),(23,1)):
    G = power(4*M,p)
    assert power(d,p,G)==(1,0) and (G==(1,0))==(d==1)
    assert not trace_hits(p,d,8) or not trace_hits(p,d,9)
    u,v = (t(205,p*p)+8)%(p*p),(t(205,p*p)+9)%(p*p)
    assert u%p and v%p
    print("targeted prime, actual d, k=205 residues:",p,d,u,v)

p = 14699
q = p*p
U,V = (4761,7126),(14670,7735)
assert n(p)==14700
assert resultant(3,-58)%p==0 and resultant(3,-58)%q!=0
assert U!=V and power(3,p,U)==power(3,p,V)==(5424,10274)
assert power(n(p)//gcd(n(p),128),p,U)==(1,0)
assert power(n(p)//gcd(n(p),128),p,V)==(1,0)

def lift(W,o):
    def f(Z):
        return ((2*Z[0]+178)**2-(16400 if o==8 else 14400))%q
    x,y = W
    N = x*x-250*y*y
    assert N%p==1 and f(W)%p==0
    Z = mul(W,((1-(N-1)*pow(2,-1,q))%q,0),q)
    a,b = f(Z),f(mul(Z,(1,p),q))
    j = (-a//p*pow((b-a)//p%p,-1,p))%p
    Y = mul(Z,(1,p*j),q)
    assert (Y[0]**2-250*Y[1]**2)%q==1 and f(Y)==0
    return Y

assert power(n(p),q,lift(U,8))==(1,18226760)
assert power(n(p),q,lift(V,9))==(1,174727013)

for p,d,o,rr,want in ((9887,103,9,(28,91),(5094,38)),
                     (77171,6431,8,(297,2558),(61906,42985))):
    K = []
    q = p*p
    for r in rr:
        x,y = (t(r,q)+o)%q,(t(r+d,q)+o)%q
        assert x%p==y%p==0
        j = (-x//p*pow((y-x)//p%p,-1,p))%p
        k = r+d*j
        assert (t(k,q)+o)%q==0
        K.append(k%p)
    assert tuple(K)==want and K[0]!=K[1]

q = 4259**2
assert prime(4259) and 4259%4==3 and power(M,q)==(1,0)
assert (2*t(0,q)+73)%q==4259*4017
print("PASS: tame intersection, unequal lifts, frozen e=73")
