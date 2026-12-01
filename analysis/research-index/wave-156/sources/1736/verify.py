from math import gcd, isqrt

def order(a, p):
    x, k = a, 1
    while x != 1:
        x, k = x*a % p, k+1
    return k

for p in (130439, 72031):
    assert p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))
    r, s = order(9, p), order(25, p)
    g = gcd(r, s)
    A, B = r//g, s//g
    gen, target = pow(9, A, p), pow(25, B, p)
    x, slope = 1, 0
    while x != target:
        x, slope = x*gen % p, slope+1

    rows = []
    for w in range(-300, 0):
        if w % B == 0:
            x = (-slope*(w//B) + g//2) % g - g//2
            u = A*x
            rows.append((max(abs(u), abs(w)), u, w))
    height, u, w = min(rows)
    assert height < min(301, r, s)
    M = p*p
    D = (pow(9, max(u, 0), M)*pow(25, max(w, 0), M)
         - pow(9, max(-u, 0), M)*pow(25, max(-w, 0), M)) % M
    assert D % p == 0 and D != 0
    print(p, r, s, u, w, D)
