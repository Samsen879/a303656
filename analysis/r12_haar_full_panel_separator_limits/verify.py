from math import isqrt

def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))

def factors(n):
    out = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            w = 1
            while n % d == 0:
                n //= d
                w *= d
            out.append((d, w))
        d += 1
    if n > 1:
        out.append((n, n))
    return out

def order(a, p):
    n = p-1
    for q, _ in factors(n):
        while n % q == 0 and pow(a, n//q, p) == 1:
            n //= q
    return n

def row(p):
    a, b = order(9,p), order(pow(5,18,p),p)
    y = max([p] + [q*w for q,w in factors(a)+factors(b)])
    return (y,p,a,b)

rows = sorted(row(p) for p in range(7,332,4)
              if prime(p) and p not in (7,19,31,11,71))
rows = [r for r in rows if 211 < r[0] <= 331]
assert rows == [(243,163,81,3),(271,271,15,3),(289,103,17,17),
                (289,239,119,119),(307,307,17,17),(331,331,165,55)]

def read(p,i,j):
    return (pow(3,630*i,p)+pow(5,5+90*j,p)) % p

hist = [0]*331
before = after = 0
for i in range(11):
    for j in range(11):
        t = read(331,i,j)
        hist[t] += 1
        if read(23,i,j) and read(67,i,j) and read(199,i,j) != 141:
            before += 1
            after += t != 57
assert (max(hist),before,after) == (2,98,96)
ps = (2003,6007,42043)
assert all(prime(p) and p%4 == 3 for p in ps)
check = [(row(p)[0], row(p)[3]) for p in ps]
assert check == [(2003,1001),(6007,1001),(42043,7007)]
print(before, after, check)
