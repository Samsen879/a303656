from math import gcd, isqrt

def powers(a, B):
    out = [1]
    while out[-1]*a < B:
        out.append(a*out[-1])
    return out

def labels(B):
    return [(a,b,x+y) for a,x in enumerate(powers(3,B))
            for b,y in enumerate(powers(5,B)) if x+y <= B]

def order(a,p):
    return next(k for k in range(1,p) if pow(a,k,p) == 1)

def divisors(x):
    for j in range(1,isqrt(x)+1):
        if x % j == 0:
            yield j
            if j*j != x:
                yield x//j

def proper(r,R):
    return 1 < gcd(r,R) < min(r,R)

def cutoff(p,B):
    small, full = labels(B), labels(2*B)
    A = 1+max(a for a,b,w in small)
    E = 1+max(b for a,b,w in small)

    def mates(rows,c,d,t):
        return sorted({v for a,b,v in rows if a!=c and b!=d and v%p==t})

    tail = 0
    for c in range(A+order(3,p)):
        for d in range(E+order(5,p)):
            V = mates(small,c,d,(pow(3,c,p)+pow(5,d,p))%p)
            assert len(V) >= 2
            tail = max(tail,gcd(*(v-V[0] for v in V)))

    best = 0
    for c,d,w in small:
        V = [v for v in mates(full,c,d,w%p) if v!=w]
        assert V[0] <= B
        if V[0] < w:
            g = gcd(*(w-v for v in V if v<w))
            candidates = (p*j for j in divisors(g//p)) if g>=best else ()
        else:
            delta = V[0]-w
            candidates = [delta]+[delta+p*j for j in divisors(delta//p)]
        for r in candidates:
            if r>best and not any(proper(r,w+r-v) for v in V if v<w+r):
                best = r
    assert best >= tail
    return best,tail

for p,B,d,g in ((13,80312,80080,6552), (17,177148,18615,1666),
                (29,16302032,1148516,696),
                (41,10**13,3814700062950,14346720)):
    assert cutoff(p,B) == (d,g)

n = 3814700122004
r, R = n-3**10-5, n-3**6-5**18
assert [(a,b) for a,b,w in labels(n-1)
        if a!=10 and b!=1 and (n-w)%41==0] == [(6,18)]
assert r == 1335843*R and not proper(r,R)
assert gcd(n-14,R) == 410 and proper(n-14,R)
assert gcd(r+41,R+41) == 41 and proper(r+41,R+41)
q = 59600874709
assert q%4 == 1 and all(q%d for d in range(2,isqrt(q)+1))
assert n-3-5**12 == 64*q == 1024840**2+1662576**2

w=3**18+5**21
v=3**6+5**18
assert v < w and proper(1640,1640+w-v) and gcd(1640,1640+w-v)==820
assert (w-v)%820==0 and not proper(820,820+w-v)
