from fractions import Fraction as F
from math import gcd, isqrt

PS = (443,647,1259)
PH = ((0,0),(0,5))
ST = ((0,0),(1,0))
D = 17
PREFIX = ((315,35),(11,11),(23,23),(29,29))

def orbit(a,p):
    out,x = [1],a
    while x!=1:
        out.append(x)
        x=x*a%p
    return out

def pack(p):
    assert p%4==3 and all(p%t for t in range(2,isqrt(p)+1))
    A,B = orbit(pow(3,16,p),p),orbit(pow(5,144,p),p)
    a,b = len(A),len(B)
    assert all(gcd(a,x)==gcd(b,y)==1 for x,y in PREFIX)
    assert a%D==b%D==0
    den = (a//D)*(b//D)
    table = {}
    for c,d in PH:
        U = [t*pow(3,c,p)%p for t in A]
        V = [t*pow(5,d,p)%p for t in B]
        for s,t in ST:
            hits = [0]*p
            for x in U[s::D]:
                for y in V[t::D]:
                    hits[(x+y)%p] += 1
            assert sum(hits)==den and max(hits)<=min(a//D,b//D)
            z = [den-p*h for h in hits]
            assert sum(z)==0
            table[((c,d),(s,t))] = z
    return (a,b),p*den,table

DATA = {p:pack(p) for p in PS}
orders = [DATA[p][0] for p in PS]
assert orders==[(221,221),(323,323),(629,629)]
assert all(gcd(A[0],B[0])==gcd(A[1],B[1])==17
           for i,A in enumerate(orders) for B in orders[i+1:])
print("orders",orders)

def gram(p,h,k,s,t):
    _,d,A = DATA[p]
    return F(sum(x*y for x,y in zip(A[h,s],A[k,t])),p*d*d)

def crt_cov(p,q,h,k):
    return sum(gram(p,h,k,s,t)*gram(q,h,k,s,t)
               for s in ST for t in ST)/4

def pair(n,p,q,h):
    _,d,A = DATA[p]
    _,e,B = DATA[q]
    return F(sum(A[h,s][n%p]*B[h,s][n%q] for s in ST),2*d*e)

def inner(xs,ys):
    return sum(x*y for x,y in zip(xs,ys))/len(xs)

p,q,t = PS
n0 = 32843
mods = []
for c,d in PH:
    z = n0-pow(3,c+16,1728)-pow(5,d,1728)
    mods.append((z%8,z%27))
assert mods==[(1,10),(5,18)]
print("core residues",mods)

ns = [n for n in range(2**15+1,2**16+1) if n%216==11]
assert len(ns)==152 and n0 in ns
A = [[pair(n,p,q,h) for n in ns] for h in PH]
B = [[pair(n,p,t,h) for n in ns] for h in PH]
same,actual = crt_cov(p,q,*PH),inner(*A)
assert same==F(3905133,4951842978634011772)
assert actual==F(263235679583,185911992789835337967968)
print("443*647 cross-phase CRT, actual",same,actual)

# Condition on the common prime p. The q and t target means vanish.
for prime in (q,t):
    assert all(sum(v)==0 for v in DATA[prime][2].values())
cross = inner(A[0],B[1])
assert cross==F(4965672529,9269651063858442704408)
print("different products cross-phase CRT, actual",0,cross)

V = [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
assert all(n%16 in (3,11) for n in ns)
chosen = [V[int(n%16==11)][i] for i,n in enumerate(ns)]
diag = sum(crt_cov(p,s,h,h) for s in (q,t) for h in PH)
bound = (7+F((p*t)**2,len(ns)))*diag
assert inner(chosen,chosen)<=bound
print("actual selected mean square",inner(chosen,chosen))

# Literal full CRT check of the same-denominator phase Gram.
_,d,X = DATA[p]
_,e,Y = DATA[q]
u,v = PH
tot = 0
for a in range(p):
    for b in range(q):
        tot += (sum(X[u,s][a]*Y[u,s][b] for s in ST)
                *sum(X[v,s][a]*Y[v,s][b] for s in ST))
assert F(tot,4*p*q*d*d*e*e)==same
print("dense CRT cells",p*q)
