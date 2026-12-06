from math import gcd

def inertfree(n):
    n = abs(n)
    assert n > 0
    p = 2
    while p*p <= n:
        if n % p == 0 and p % 4 == 3:
            return False
        while n % p == 0:
            n //= p
        p += 1
    return n % 4 != 3

s, t = 3**8+5**8, 3**16+5**8
h = t-s
assert h % 864 == 0
H, X, R = h//4, 10**12, 10**6
left, right = 6*X//10, 8*X//10

for r, y0, expected in [(71,54,(55,50,50)), (179,0,(50,45,45))]:
    counted = passed = 0
    targets = set()
    for a in range(216*290+1,216*386+1,216):
        if gcd(a,216*H) != 1:
            continue
        for b in range(216*290,216*386,216):
            if gcd(a,b) != 1:
                continue

            def scaled(y):
                return (H-b*y+a*a)**2+a*a*(y+b)**2

            def first_above(limit):
                lo,hi = R//8,2*R
                assert scaled(lo) <= limit < scaled(hi)
                while lo < hi:
                    y = (lo+hi)//2
                    if scaled(y) <= limit:
                        lo = y+1
                    else:
                        hi = y
                return lo

            lo = first_above(a*a*(left-s))
            hi = first_above(a*a*(right-s))
            v = H*pow(b,-1,a)%a
            base = v+a*((y0-v)*pow(a,-1,216)%216)
            ys = range(lo+(base-lo)%(216*a),hi,216*a)
            direct = [y for y in range(lo+(y0-lo)%216,hi,216)
                      if (b*y-H)%a == 0]
            assert list(ys) == direct
            for y in ys:
                x = (H-b*y)//a
                n = s+(x+a)**2+(y+b)**2
                assert left < n <= right and n%216 == r
                assert n-t == (x-a)**2+(y-b)**2 > 0
                counted += 1
                if (inertfree(gcd(x+a,y+b))
                    and inertfree(gcd(x-a,y-b))):
                    passed += 1
                    targets.add(n)
    assert (counted,passed,len(targets)) == expected
    print(r,counted,passed,len(targets))
