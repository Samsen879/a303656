from math import gcd, isqrt

GS = (1, 2, 3, 4, 6, 8, 12, 24)

def gate(Q, g, e, alpha):
    if 24 % (g*2**e) or (e == 0 and g % 2):
        return set()
    k = 24 // (g*2**e)
    return {r for r in range(216)
            if (r%2 == k%2 == 0 if e == 0 else (r+k-g)%2 == 0)
            and (2**e*(r*r+k*k+g*g*Q*Q)-(4*alpha+48)*Q)%864 == 0}

cases = live = 0
for Q in range(1, 865, 4):
    if Q % 3 == 0:
        continue
    for g in GS:
        for e in (0, 1):
            A, B = [gate(Q,g,e,p) for p in (73,181)]
            assert {(r+108)%216 for r in A} == B
            assert all(r%(4 if e == 0 else 2) == e for r in A)
            cases += 1
            live += bool(A)
assert (cases,live) == (2304,704)
assert gate(5,2,0,73) == {76,140}
assert gate(5,2,0,181) == {32,184}

Z, H = 10**6, 10**4
lo, hi = 31958, 31973
assert 16*(Z+H+12) < 625*lo  # any admissible |r|/q is < 12.5
assert hi == 17**2+178**2 and gcd(17,178) == 1 and hi%864 == 5
for a in range(1,isqrt(hi)+1):
    for b in range(1,isqrt(hi-a*a)+1):
        q = a*a+b*b
        if not lo <= q <= hi or gcd(a,b) != 1:
            continue
        # Four unit rotations reduce every direction to the positive quadrant.
        for g in GS:
            n = 24//g
            c = -n*pow(b,-1,a)%a
            d = (n+b*c)//a
            j = (2*(a*c+b*d)+q)//(2*q)
            c, d = c-a*j, d-b*j
            assert 2*abs(a*c+b*d) <= q and a*d-b*c == n
            for j in range(-12,13):
                C, D = c+a*j,d+b*j
                if len({g*a%2,g*b%2,C%2,D%2}) != 1:
                    continue
                m = ((g*a-D)//2)**2+((g*b+C)//2)**2
                assert ((g*a+D)//2)**2+((g*b-C)//2)**2 == m+24
                assert not (Z < m <= Z+H and m%216 in (73,181))
print(cases, live, (lo,hi), "empty in both phases; 31973 phase-live")
