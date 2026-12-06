from math import gcd, isqrt

def lift(d, p, r, k):
    if not k:
        return 0, 1
    assert (r*r-r+d) % p == 0
    step = pow(2*r-1, -1, p)
    m = p
    for _ in range(1, k):
        q = (r*r-r+d)//m
        r += (-q*step % p)*m
        m *= p
        assert (r*r-r+d) % m == 0
    return r, m

def canonical(a, b, c):
    while True:
        q = (a-b)//(2*a)
        b, c = b+2*a*q, c+b*q+a*q*q
        if a <= c:
            return a, abs(b) if a == c else b, c
        a, b, c = c, -b, a

def key(P, p, rp, e, b):
    d = (P+1)//4
    u, m = lift(d, 2, 0, abs(e))
    v, n = lift(d, p, rp, abs(b))
    if e < 0:
        u = (1-u) % m
    if b < 0:
        v = (1-v) % n
    r = u+m*((v-u)*pow(m, -1, n) % n) if n > 1 else u
    a = m*n
    c, rem = divmod(r*r-r+d, a)
    assert rem == 0
    return canonical(a, 1-2*r, c)

def meetings(P, p, rp, depth, rows, width):
    baby = {key(P,p,rp,3*i,0): i for i in range(width)}
    assert len(baby) == width
    hits, calls = [], 0
    for b, w in rows:
        for j in range(2*w//width+1):
            g = key(P,p,rp,3*(depth+w-width*j),3*(1-b))
            calls += 1
            if g in baby:
                e = -w+width*j+baby[g]
                if e <= w:
                    hits.append((e,b))
    return hits, calls

z = 3**540+5**270+7986363-3**113-5**200
C, rem = divmod(z, 441*39929)
assert rem == 0 and C.bit_length() == 832
s = isqrt(C)+452
P = s*s-C  # Uses the earlier ECPP certificate for this exact donor.
assert P % 24 == 7 and P > 4*s
d = (P+1)//4
r, two = lift(d, 2, 0, 214)
p = 7673
assert all(p % j for j in range(2,isqrt(p)+1))
B, rem = divmod(r*r-r+d, two)
assert rem == 0
R, rem = divmod(B, p)
assert rem == 0 and gcd(R,2*p*P*C) == gcd(p,C) == 1
assert B == 1544293498955754734405403684448946610896017333175185637690908771
cap = isqrt(P//3)
assert R*p*p > cap and R*R > cap
rows = [(b,(cap//(R*p**abs(b))).bit_length()-1) for b in (-1,0,1)]
assert rows == [(-1,2),(0,15),(1,2)]
assert meetings(P,p,r%p,214,rows,6) == ([],8)
assert all(key(P,p,r%p,3*(e-214),3*(b-1)) != (1,1,d)
           for b,w in rows for e in range(-w,w+1))

assert 10*10-10+50 == 4*5*7
hits, _ = meetings(199,5,0,2,[(-1,1),(0,1),(1,1)],2)
assert hits == [(1,-1),(0,0),(-1,1)]
assert 31333**2+199*1304**2 == 1097**3 and gcd(1304,1097) == 1
assert 1097 == 36**2-199 == 16**2+29**2
assert 869 == 11*79 and 869 % 121 != 0
print("Literal: 41 oriented ideals, no 3-torsion. Controls verified.")