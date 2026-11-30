from collections import Counter
from fractions import Fraction as F

q, X = 1512, 2**400

def orbit(a, m):
    seen, t = {}, 1
    while t not in seen:
        seen[t] = len(seen)
        t = t*a % m
    return list(seen)[seen[t]:]

def powers(a):
    out, t = [], 1
    while t <= 2*X:
        out.append(t)
        t *= a
    return out

def kernel(m):
    sq = Counter(x*x % m for x in range(m))
    out = Counter()
    for a in sq:
        for b in sq:
            out[(a+b) % m] += sq[a]*sq[b]
    return out

def law(m):
    return Counter((a+b) % m for a in orbit(3,m) for b in orbit(5,m))

K, K5 = kernel(q), kernel(5)
L, P = law(q), law(5*q)
tags = [(a+b,b==1) for a in powers(3) for b in powers(5) if a+b<=2*X]

def height(s):
    return max(0,2*X-s)-max(0,X-s)

u = [F(4,5)+F(int(t in (1,4)),2) for t in range(5)]
assert sum(u)/5 == 1
assert sum((v-1)**2 for v in u)/5 == F(3,50)

for r in (71,179):
    H, ratios = [], []
    for j in range(r,q,216):
        if j%7 not in (0,2,4):
            continue
        h = F(sum(w*K[(j-s)%q] for s,w in L.items()),q*sum(L.values()))
        H.append(h)
        for t in range(5):
            z = sum(w*K[(j-s)%q]*K5[(t-s)%5] for s,w in P.items())
            assert F(z,5*q*sum(P.values())) == h*u[t]
        base = sum(K[(j-s)%q] for s,_ in tags)
        live = sum(height(s)*K[(j-s)%q] for s,_ in tags)
        bad = sum(height(s)*K[(j-s)%q] for s,b in tags if b)
        assert live > 0 and X*base <= 4*live and 300*bad <= 31*live
        ratios.append((j%7,bad*10**6//live))
    print(r,len(tags),ratios,F(3,350)*sum(h*h for h in H))

assert max(5**162,3**182) <= X//2
b = 2**200
assert F(256*q*(b+q),3*X) < F(1,10000)
assert F(256*q*108*(b+5*q),75*X) < F(1,10000)
assert F(24*q,5*X) < F(1,10000)
assert F(12*q,5*X) < F(1,1000)
assert (F(3,25)-F(31,1500)-F(1,10000))/F(10001,10000) - F(1,10000) > F(99,1000)
assert F(99,1000)**2/F(241,1000) > F(1,25)
print("effective floor", F(26,25))
