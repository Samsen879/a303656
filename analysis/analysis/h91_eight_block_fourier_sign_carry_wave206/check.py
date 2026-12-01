from math import isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112

def mul(a, b, m):
    x, y = a
    v, w = b
    return (x*v+10*y*w) % m, (x*w+y*v) % m

def eta(k, m):
    a, b = (1, 0), (19, 6)
    while k:
        if k & 1:
            a = mul(a, b, m)
        b = mul(b, b, m)
        k //= 2
    return a

def old_block(x, r, s, m):
    return (x**8+5*x**6+7*x**4+5*x*x+1
            + s*r*(x**7+2*x**5+2*x**3+x)) % m

def mobius(k):
    if any(k % (p*p) == 0 for p in (2, 3, 5)):
        return 0
    return (-1)**sum(k % p == 0 for p in (2, 3, 5))

N = 240
divisors = [d for d in range(1, 121) if 120 % d == 0]
# Minus on exact order 120, plus elsewhere.
J = [N*(k == 0)-2*sum(d*mobius(120//d) for d in divisors if k % d == 0)
     for k in range(N)]

a, b, H = 56, 325, 43192
A, B, C = 17600*b*b+2*a*b, a*(2*b-a), 356*a*b
assert E % 24 == 0 and H*H == A+B+C

for p, order, old in ((4481, 40, 1), (63361, 120, -1), (264961, 240, 1)):
    assert all(p % k for k in range(2, isqrt(p)+1))
    m = p*p
    r = next(k for k in range(1, p) if k*k % p == 10)
    r = (r-(r*r-10)*pow(2*r, -1, m)) % m
    assert r*r % m == 10
    x, y = eta(E//24, m)
    x40, y40 = eta(5*E, m)
    x80, y80 = eta(10*E, m)
    for rr, old_sign in ((r, old), (-r, -old)):
        u = (x+y*rr) % m
        assert pow(u, order, p) == 1
        assert all(pow(u, order//q, p) != 1
                   for q in (2, 3, 5) if order % q == 0)
        D = pow(u, N, m)-1
        assert D % p == 0 and D % m != 0
        z = pow(u, 6 if order == 240 else 3, m)
        assert [s for s in (-1, 1) if old_block(z, rr, s, m) % p == 0] == [old_sign]

        j = sum(c*pow(u, k, m) for k, c in enumerate(J))
        dj = sum(k*c*pow(u, k, m) for k, c in enumerate(J))
        eps = -1 if order == 120 else 1
        assert (N*j-eps*N*N) % m != 0
        assert (N*j-D*dj-eps*N*N) % m == 0

        w = eps*(H*H+(A-B)*x40*y40*rr)
        rhs = H*H*((A+B)*x80+C+(A-B)*y80*rr)
        assert (w*w-rhs) % m == 0
        print(p, rr % m, order, old_sign, eps)