from math import gcd, isqrt

S = 39929

def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p)+1))

def roots5(n, D):
    r = next(i for i in range(1, 5) if (i*i-n) % 5 == 0)
    m, inv = 5, pow(2*r, -1, 5)
    while m < D:
        r += m*((n-r*r)//m*inv % 5)
        m *= 5
    assert m == D and (r*r-n) % D == 0
    return r, D-r

def local_square(a, p, e):
    a %= p**e
    if not a:
        return True
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v % 2 == 0 and pow(a % p, (p-1)//2, p) == 1

def paired(C, h, kappa):
    D = 5**(2*h)
    n = kappa*kappa*S*C
    R = isqrt(n)
    counts = [0]*5
    hits = []
    for r in roots5(n, D):
        for w in range(r, R+1, D):
            if kappa == 2 and w % 2 == 0:
                continue
            for j in range(1, R//D+1, kappa):
                counts[0] += 1
                T, rem = divmod(n-w*w-(D*j)**2, D)
                assert rem == 0
                if T < 2*w*j:
                    continue
                counts[1] += 1
                a, b = T+2*w*j, T-2*w*j
                if not all(local_square(v, 3, 111) for v in (a,b)):
                    continue
                counts[2] += 1
                if not all(local_square(v, 5, 18) for v in (a,b)):
                    continue
                counts[3] += 1
                x, y = isqrt(a), isqrt(b)
                counts[4] += x*x == a or y*y == b
                if x*x == a and y*y == b:
                    hits.append((w,j,x,y))
    return counts, hits

assert prime(S) and S == 100**2 + 173**2

# Axis: (2 + 125i)(1116 + 5125i).
Cp = 15629*689
assert prime(15629) and 15629 == 2**2+125**2
assert Cp == 950**2+3141**2
assert 638393**2+149750**2 == S*Cp and 149750%125 == 0
assert paired(Cp,3,1)[1] == [(2232,41,1198,1034)]

# Diagonal: (-3 - 125i)(-7171 - 1625i)/2.
Cp = 7817*677
assert prime(7817) and 7817 == 61**2+64**2 and 61+64 == 125
assert Cp == 1725**2+1522**2
assert 90806**2+450625**2 == S*Cp and 450625%125 == 0
assert paired(Cp,3,2)[1] == [(21513,13,7210,7132)]

Cn = 15629*11
assert Cn % 11 == 0 and Cn % 121 != 0 and prime(11) and 11%4 == 3
assert paired(Cn,3,1)[1] == []

N = 3**540 + 5**270 - 3**113 - 5**200 + 7986363
C, rem = divmod(N,441*S)
assert rem == 0 and C.bit_length() == 832
assert gcd(C,210*S) == 1
assert 2100**2+3633**2 == 441*S

for kappa, expected in (
    (1,[4656,2304,400,73,0]),
    (2,[4753,2352,420,80,0]),
):
    counts,hits = paired(C,90,kappa)
    assert counts == expected and hits == []
    print(kappa,counts)

print("literal C UNKNOWN")
