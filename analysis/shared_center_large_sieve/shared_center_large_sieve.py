from collections import Counter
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
        U = [x*pow(3,c,p)%p for x in A]
        V = [y*pow(5,d,p)%p for y in B]
        for s,t in ST:
            hits = [0]*p
            for x in U[s::D]:
                for y in V[t::D]:
                    hits[(x+y)%p] += 1
            assert sum(hits)==den and max(hits)<=min(a//D,b//D)
            row = [den-p*h for h in hits]
            assert sum(row)==0
            table[(c,d),(s,t)] = row
    return (a,b),p*den,table

DATA = {p:pack(p) for p in PS}
orders = [DATA[p][0] for p in PS]
assert orders==[(221,221),(323,323),(629,629)]
assert all(gcd(a,c)==gcd(b,d)==17
           for i,(a,b) in enumerate(orders) for c,d in orders[i+1:])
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
mods = []
for c,d in PH:
    z = 32843-pow(3,c+16,1728)-pow(5,d,1728)
    mods.append((z%8,z%27))
assert mods==[(1,10),(5,18)]
print("core residues",mods)
ns = [n for n in range(2**15+1,2**16+1) if n%216==11]
assert len(ns)==152
A = [[pair(n,p,q,h) for n in ns] for h in PH]
B = [[pair(n,p,t,h) for n in ns] for h in PH]
same,actual = crt_cov(p,q,*PH),inner(*A)
assert same==F(3905133,4951842978634011772)
assert actual==F(263235679583,185911992789835337967968)
print("same leaf, CRT and actual",same,actual)
# Conditioning on the common p kills both other-prime means.
assert all(sum(row)==0 for k in (q,t) for row in DATA[k][2].values())
cross = inner(A[0],B[1])
assert cross==F(4965672529,9269651063858442704408)
print("different leaves, CRT and actual",0,cross)

V = [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
assert all(n%16 in (3,11) for n in ns)
chosen = [V[int(n%16==11)][i] for i,n in enumerate(ns)]
diag = sum(crt_cov(p,s,h,h) for s in (q,t) for h in PH)
old = (7+F((p*t)**2,len(ns)))*diag
star = (7+F(p*t**2,len(ns)))*diag
assert inner(chosen,chosen)<=star<old

# Every occupied hub fiber in this literal window has size one.
fiber = Counter(n%p for n in ns)
assert max(fiber.values())==1
def leaf_energy(a,s,h):
    _,dp,T = DATA[p]
    return sum(F(T[h,u][a]*T[h,v][a],4*dp**2)*gram(s,h,h,u,v)
               for u in ST for v in ST)

live = (7+t*t)*sum(leaf_energy(n%p,s,PH[int(n%16==11)])
                   for n in ns for s in (q,t))/len(ns)
assert inner(chosen,chosen)<=live<star
assert (old//star,star//live)==(442,5)
print("majorant ratio floors",old//star,star//live)
print("actual selected mean square",inner(chosen,chosen))

a = pow(t,-1,q)
b = (a*t-1)//q
while a%p==0 or b%p==0:
    a,b = a+q,b+t
assert 0<a<p*q and 0<b<p*t and gcd(a,p*q)==gcd(b,p*t)==1
assert F(a,p*q)-F(b,p*t)==F(1,p*q*t)
lifts = (a*pow(216,-1,p*q)%(p*q),b*pow(216,-1,p*t)%(p*t))
assert gcd(lifts[0],p*q)==gcd(lifts[1],p*t)==1
for s in PS:
    row = DATA[s][2][PH[0],ST[0]]
    assert len(set(row))>1 and sum(row)==0
print("nearest frequencies and gap",F(a,p*q),F(b,p*t),F(1,p*q*t))
print("inverse-216 numerators",*lifts)
