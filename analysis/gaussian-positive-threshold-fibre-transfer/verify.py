from fractions import Fraction as F
from collections import Counter

def powers(b, top):
    x = 1
    while x <= top:
        yield x
        x *= b

def cycle(b, q):
    seen = {}
    x = 1 % q
    while x not in seen:
        seen[x] = len(seen)
        x = x*b % q
    return list(seen)[seen[x]:]

def conv(a, b, q):
    c = [0]*q
    for x,u in enumerate(a):
        for y,v in enumerate(b):
            c[(x+y)%q] += u*v
    return c

X, r = 2**16, 11
tags = [a+b for a in powers(3,2*X) for b in powers(5,2*X)
        if a+b <= 2*X]
assert Counter(tags)[28] == 2

def profiles(q):
    sq = [0]*q
    for x in range(q):
        sq[x*x%q] += 1
    N = conv(sq,sq,q)
    A, U = [0]*q, [0]*q
    for h in tags:
        A[h%q] += 2*X-max(X,h)
    for x in cycle(3,q):
        for y in cycle(5,q):
            U[(x+y)%q] += 1
    # 此有限控制将活动标签权归一到总质量 1。
    E = [F(v,q*sum(A)) for v in conv(A,N,q)]
    H = [F(v,q*sum(U)) for v in conv(U,N,q)]
    assert sum(E) == sum(H) == q
    return E,H

q0,q1 = 216,1512
E0,H0 = profiles(q0)
E1,H1 = profiles(q1)
for coarse,fine in ((E0,E1),(H0,H1)):
    assert all(sum(fine[i::q0])/7 == coarse[i] for i in range(q0))
ids = list(range(r,q1,q0))
n = (2*X-r)//q0-(X-r)//q0
counts = [(2*X-i)//q1-(X-i)//q1 for i in ids]
b = n%7
tv = sum(abs(F(c,n)-F(1,7)) for c in counts)/2
assert sum(counts) == n and tv == F(b*(7-b),7*n)
assert H0[r] > F(4,5) and sum(H1[i] < F(4,5) for i in ids) == 1
print(len(tags), n, counts, tv)
print(H0[r], [str(H1[i]) for i in ids])
print(sum((E1[i]-H1[i])**2 for i in ids)/7)
