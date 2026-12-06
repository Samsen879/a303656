from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod

N = 32843
P = (1847,443,1259,647,1559)
SCOPES = ({13},{13,17},{17},{17,19},{19})
PREFIX = ((315,35),(11,11),(23,23),(29,29))

def cycle(a,p):
    out,x = [1],a
    while x!=1:
        out.append(x)
        x=x*a%p
    return out

D = {}
for p in P:
    assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
    a,b = cycle(pow(3,16,p),p),cycle(pow(5,144,p),p)
    assert all(gcd(len(a),d)==gcd(len(b),e)==1 for d,e in PREFIX)
    D[p] = a,{x:j for j,x in enumerate(b)}

def orders(p):
    return tuple(map(len,D[p]))

assert [orders(p) for p in P]==[
    (923,923),(221,221),(629,629),(323,323),(779,779)]
for i,j in combinations(range(len(P)),2):
    shared = prod(SCOPES[i]&SCOPES[j])
    assert all(shared%gcd(a,b)==0
               for a,b in zip(orders(P[i]),orders(P[j])))

def hits(p,n):
    a,b = D[p]
    for i,x in enumerate(a):
        j = b.get((n-x)%p)
        if j is not None:
            yield i,j

def unary(p,n,l):
    a,b = orders(p)
    d,e = gcd(a,l),gcd(b,l)
    h = Counter((i%d,j%e) for i,j in hits(p,n))
    return [1+F(1,p)-F(h[i%d,j%e]*d*e,a*b)
            for i in range(l) for j in range(l)]

def edge(p,n,l,r):
    assert orders(p)==(l*r,l*r)
    H = list(hits(p,n))
    S = {(i%l*l+j%l,i%r*r+j%r) for i,j in H}
    assert len(S)==len(H)
    return S

def message(p,S,weights):
    out = [(1+F(1,p))*sum(weights)/len(weights)]*289
    for a,b in S:
        out[b] -= weights[a]/len(weights)
    return out

LEFT = ((1,133),(9,78))
RIGHT = ((2,0),(158,133))
DISJOINT = ((2,0),(5,106))

def reference(S,box):
    (a,b),(c,d) = box
    diag,anti = {(a,b),(c,d)},{(a,d),(c,b)}
    cells = diag|anti
    # The only non-unique 0/1 margins on a 2x2 are (1,1) on each axis.
    if (S&cells) in (diag,anti):
        return S^cells,True
    return S,False

def example(n,right_box):
    u,v,w = unary(1847,n,13),unary(1259,n,17),unary(1559,n,19)
    A = edge(443,n,13,17)
    B = {(b,a) for a,b in edge(647,n,17,19)}
    A0,active1 = reference(A,LEFT)
    B0,active2 = reference(B,right_box)
    f,g = message(443,A0,u),message(647,B0,w)
    h = [a-b for a,b in zip(message(443,A,u),f)]
    k = [a-b for a,b in zip(message(647,B,w),g)]
    assert sum(h)==sum(k)==0

    z0 = sum(a*b*c for a,b,c in zip(v,f,g))/289
    z = sum(a*(b+d)*(c+e) for a,b,c,d,e in zip(v,f,g,h,k))/289
    l1 = sum(a*b*c for a,b,c in zip(v,h,g))/289
    l2 = sum(a*b*c for a,b,c in zip(v,f,k))/289

    mixed = [a*b*c/289 for a,b,c in zip(v,h,k)]
    corr = sum(mixed)
    lo = sum(min(0,q) for q in mixed)
    hi = sum(max(0,q) for q in mixed)
    # Each true-reference direction has transport parameter in [0,1].
    assert z-z0-l1-l2==corr and lo<=corr<=hi
    local_hi = z0+max(l1,0)+max(l2,0)
    assert z<=local_hi+hi
    return active1,active2,l1,l2,corr,z-local_hi,lo,hi

on,off = example(N,RIGHT),example(N,DISJOINT)
assert on[:2]==off[:2]==(True,True)
assert on[2]>0 and on[3]>0 and on[4]==on[5]==on[7]>0 and on[6]==0
assert off[2]>0 and off[3]>0 and off[4:]==(0,0,0,0)
assert on[4]==F(48448,3626995273868026021)
print("native overflow",on[5])
print("disjoint overflow",off[5])

targets = [n for n in range(2**15+1,2**16+1) if n%216==11]
rows = [example(n,RIGHT) for n in targets]
counts = (len(rows),sum(r[0] for r in rows),sum(r[1] for r in rows),
          sum(r[0] and r[1] for r in rows))
assert counts==(152,1,1,1)
print("window, active left, right, both",*counts)
square = sum(r[4]**2 for r in rows)/len(rows)
bound = sum(max(abs(r[6]),abs(r[7]))**2 for r in rows)/len(rows)
assert square==bound
print("actual mean square and certified envelope",square)
