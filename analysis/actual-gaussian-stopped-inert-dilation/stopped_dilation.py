from array import array
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, lcm

X, Q, b = 2**20, 216*65*7, 59
ns = list(range(b+216*((X-b)//216+1), 2*X+1, 216))
J = len(ns)

def powers(p):
    a = 1
    while a < 2*X:
        yield a
        a *= p

tags = [a+c for a in powers(3) for c in powers(5) if a+c <= 2*X]
assert (J, len(tags), len(set(tags)), tags.count(28)) == (4854,137,136,2)
r = array('I', [0])*(2*X+1)
for x in range(isqrt(2*X)+1):
    for y in range(isqrt(2*X-x*x)+1):
        r[x*x+y*y] += (1+(x>0))*(1+(y>0))

def dot(a, b):
    return F(sum(x*y for x,y in zip(a,b)), J)

def sub(a, b):
    return [x-y for x,y in zip(a,b)]

def project(v, q):
    counts, sums = Counter(n%q for n in ns), defaultdict(int)
    for n,x in zip(ns,v):
        sums[n%q] += x
    return [F(sums[n%q], counts[n%q]) for n in ns]

# Route 1. Use the original square lattice and stop each positive residual.
last = 0
while 9**last <= 2*X:
    last += 1
raw = [[0]*J for _ in range(last+1)]
zero = [0]*J
for i,n in enumerate(ns):
    for s in tags:
        u = n-s
        if u == 0:
            zero[i] += 1
        if u <= 0 or not r[u]:
            continue
        k = 0
        while u%9 == 0:
            assert r[u] == r[u//9]
            u //= 9
            k += 1
        assert u%3
        raw[k][i] += r[n-s]

# Route 2. Form the scaled labels and solve each actual window fiber.
index = {n:i for i,n in enumerate(ns)}
tails, report = [], []
for k in range(last+1):
    D = 9**k
    shifts = defaultdict(list)
    for s in tags:
        shifts[s%D].append(s//D)
    g = gcd(216,D)
    q = 216//g
    tail, shell = [0]*J, [0]*J
    energy, means, sizes = F(0), {}, []
    for a in sorted({n%D for n in ns}):
        assert (b-a)%g == 0
        m0 = (b-a)//g * pow(D//g,-1,q) % q
        lo, hi = (X-a)//D, (2*X-a)//D
        values = []
        for m in range(lo+1+(m0-lo-1)%q, hi+1, q):
            i = index[a+D*m]
            us = [m-t for t in shifts[a] if m>t]
            tail[i] = sum(r[u] for u in us)
            shell[i] = sum(r[u] for u in us if u%3)
            values.append(tail[i])
        j = len(values)
        means[a] = F(sum(values),j)
        sizes.append(j)
        energy += F(j,J)*F(sum(v*v for v in values),j)
    assert sum(sizes) == J and energy == dot(tail,tail)
    assert shell == raw[k]
    assert tail == [sum(v[i] for v in raw[k:]) for i in range(J)]
    assert project(tail,lcm(216,D)) == [means[n%D] for n in ns]
    tails.append(tail)
    report.append((k,len(sizes),min(sizes),max(sizes),sum(tail)))
assert not any(tails[-1])
assert [x[-1] for x in report] == [1733440,345668,61012,6776,716,52,0,0]
print("depth/fibers/min/max/tail sum", report)

full = [a+c for a,c in zip(tails[0],zero)]
p0,p1,p2 = [project(full,q) for q in (Q,3*Q,9*Q)]
parts = [sub(p1,p0),sub(p2,p1),sub(full,p2)]
assert all(dot(parts[i],parts[j]) == 0 for i in range(3) for j in range(i))
res = sub(full,p0)
energy = dot(res,res)
assert energy == sum(dot(v,v) for v in parts) == F(474526892,133485)
sh = [sub(raw[k],project(raw[k],Q)) for k in (1,2)]
cross = dot(*sh)
assert cross == F(600784,133485)
print("Q residual energy, cross(shell 1,shell 2)",energy,cross)

assert [pow(5,d,81) for d in (17,35,53)] == [11,38,65]
s = 3**4 + 5**17
native = [s+w for w in (405,1701,3645)]
assert all(s<n<=2*s and n%216==11 for n in native)
assert r[405] == r[3645] == r[45] == r[5] == 8
assert r[1701] == r[189] == 0
assert sum((a*a+c*c)%8==5 for a in range(8) for c in range(8)) == 16
print("actual deep branch targets/counts",native,[r[n-s] for n in native])
