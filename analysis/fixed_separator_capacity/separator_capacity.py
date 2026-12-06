from fractions import Fraction as Q
from itertools import combinations
from math import gcd, isqrt, prod

Y, F0 = 35801, (3,5,7,11,23,29)

def primes(n):
    b = bytearray(b"\1")*(n+1)
    b[:2] = bytes(2)
    for p in range(2,isqrt(n)+1):
        if b[p]:
            b[p*p:n+1:p] = bytes((n-p*p)//p+1)
    return [p for p,x in enumerate(b) if x]

PR = primes(Y)

def order(x,p):
    d = m = p-1
    for r in PR:
        if r*r > m:
            break
        if m%r == 0:
            while m%r == 0:
                m //= r
            while d%r == 0 and pow(x,d//r,p) == 1:
                d //= r
    if m > 1:
        while d%m == 0 and pow(x,d//m,p) == 1:
            d //= m
    return d

def family(L):
    return [p for p in PR if p>71 and p%4==3
            and all((p-1)%r for r in F0)
            and all((p-1)%l==0 and pow(3,(p-1)//l,p)!=1 for l in L)]

rows = family((13,))
orders = {p:(order(pow(3,16,p),p),order(pow(5,144,p),p)) for p in rows}
assert len(rows) == 36
assert all(a%13==0 and gcd(a*b,prod(F0))==1 for a,b in orders.values())

def strip(a,q):
    while a%q == 0:
        a //= q
    return a

edges = [(p,q) for p,q in combinations(rows,2)
         if any(gcd(strip(a,13),strip(b,13))>1
                for a,b in zip(orders[p],orders[q]))]
assert edges == [(443,34919),(26183,29147)]
assert [gcd(orders[p][0],orders[q][0]) for p,q in edges] == [221,247]
assert family((13,17)) == list(edges[0])
assert family((13,19)) == list(edges[1])
first = set(rows)-{q for p,q in edges}
second = set(rows)-first
assert len(first)==34 and len(second)==2
assert all(not {p,q}<=block for p,q in edges for block in (first,second))
print("rows, conflicts, maximum, blocks suffice",len(rows),edges,len(first),2)

X = 2**15
targets = [n for n in range(X+1,2*X+1) if n%216==11]
assert len(targets)==152 and 32843 in targets

def cycle(g,p,d):
    x, out = 1, []
    for _ in range(d):
        out.append(x)
        x = x*g%p
    assert x==1 and len(set(out))==d
    return out

def values(p):
    a,b = orders[p]
    A = cycle(pow(3,16,p),p,a)
    B = set(cycle(pow(5,144,p),p,b))
    return [Q(p*sum((n-x)%p in B for x in A),(p+1)*a*b) for n in targets]

loss = [Q(0)]*len(targets)
for p,q in edges:
    loss = [v+min(a,b) for v,a,b in zip(loss,values(p),values(q))]
at_target = loss[targets.index(32843)]
mean = sum(loss)/len(targets)
assert all(v>0 for v in loss)
assert at_target == Q(2045013102235774319,32490149146129554614280)
assert mean == Q(31086297512772976615,493850267021169230137056)
print("actual targets, at 32843, mean one-block loss",len(targets),at_target,mean)
