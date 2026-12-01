from fractions import Fraction

def inert_part(n):
    assert n > 0
    f, p = 1, 2
    while p*p <= n:
        a = 0
        while n % p == 0:
            n //= p
            a += 1
        if p % 4 == 3:
            if a % 2:
                return 0
            f *= p**(a//2)
        p += 1
    return 0 if n % 4 == 3 else f

def vp(n,p):
    assert n != 0
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a

s, t = 3**4+5**3, 3**10+5**6
assert (s,t) == (206,74674)

def both_div(r,p,a,b):
    if (s-t) % p**min(a,b):
        return Fraction(0)
    base = 3 if p == 3 else 0
    if ((s-r) % p**min(base,a) or (t-r) % p**min(base,b)):
        return Fraction(0)
    return Fraction(1,p**max(0,a-base,b-base))

for r, expected in [(71,(48,40,8,37)), (179,(50,43,7,43))]:
    all_hits = kept = tail = branch = 0
    for u in range(1000,1500):
        n = r+216*u
        x,y = n-s,n-t
        f,g = inert_part(x),inert_part(y)
        if not f or not g:
            continue
        assert inert_part(x//f**2) == inert_part(y//g**2) == 1
        assert f*f*(x//f**2)-g*g*(y//g**2) == t-s
        all_hits += 1
        kept += max(f,g) <= 9
        tail += max(f,g) > 9
        branch += (f,g) == (9,1)
    assert (all_hits,kept,tail,branch) == expected

    for p, depths in [(3,range(3)), (7,range(2)), (11,range(2))]:
        base = 3 if p == 3 else 0
        for a in depths:
            for b in depths:
                i,j = 2*a,2*b
                predicted = sum((-1)**(e+d)*both_div(r,p,i+e,j+d)
                                for e in (0,1) for d in (0,1))
                period = p**max(0,i+1-base,j+1-base)
                hits = 0
                for u in range(period):
                    n = r+216*(period+1000+u)
                    hits += vp(n-s,p) == i and vp(n-t,p) == j
                assert Fraction(hits,period) == predicted

print('actual inert-square decomposition and exact tail fixtures passed')
