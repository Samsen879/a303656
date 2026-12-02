from math import gcd, isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400
g = gcd(E, S)
d, r = divmod(S, 657*275*g)
assert (g, r, d.bit_length()) == (600836544, 0, 755)
assert 6048*200*88*9*d <= ((2**264-11)//6)**3

def ring(m):
    def red(a, b):
        return (a % m, b % m) if m else (a, b)
    def mul(u, v):
        a, b = u
        c, e = v
        return red(a*c-49284*b*e, a*e+b*c-356*b*e)
    def sub(u, v):
        return red(u[0]-v[0], u[1]-v[1])
    def D(n, t):
        x, y = (2, 0), t
        for bit in bin(n)[2:]:
            z = sub(mul(x, y), t)
            if bit == '1':
                x, y = z, sub(mul(y, y), (2, 0))
            else:
                x, y = sub(mul(x, x), (2, 0)), z
        return x
    def norm(A, B, C):
        x, y, z = D(A, (38, 0)), D(B, (0, 1)), D(C, (-356, -1))
        f = sub(mul(x, x), sub(mul(mul(x, y), z), mul(y, y)))
        u, v = sub(f, sub((4, 0), mul(z, z)))
        return red(u*u-356*u*v+49284*v*v, 0)[0]
    return D, norm

p = 8566145281
qs = (2, 3, 5, 7, 11, 29, 37)
assert p-1 == 256*81*5*7*11*29*37
assert all(all(q % j for j in range(2, isqrt(q)+1)) for q in qs)
assert pow(19, p-1, p) == 1
assert all(gcd(pow(19, (p-1)//q, p)-1, p) == 1 for q in qs)
eps, u, v = 2397345324, 4706502153, 1680348962
assert (eps-3)**2 % p == 10
def F(x):
    return x*x+356*x+49284
s, t = ((x+pow(x, -1, p)) % p for x in (u, v))
assert s != t and F(s) % p == F(t) % p == 0
orders = (389370240, 38937024, 611867520)
for x, n in zip((eps**2, u, v), orders):
    assert (p-1) % n == 0 and pow(x, n, p) == 1
    assert all(pow(x, n//q, p) != 1 for q in qs if n % q == 0)
assert gcd(*orders) == 5562432
assert tuple(n//5562432 for n in orders) == (70, 7, 110)
assert pow(eps**2, 4200, p)*pow(u, 7, p)*pow(v, -13090, p) % p == 1
D, M = ring(p*p)
assert gcd(D(15*g*d, (38, 0))[0]-1, p*p) == p
assert F(D(10*E, (38, 0))[0]) % p == 5397402917
assert M(4200, 7, 13090) == p*1086831063
assert gcd(M(4200, 7, 12980), p*p) == 1
assert ring(0)[1](4200, 7, 13090).bit_length() == 408116
print("Exact native signed-depth positive/negative controls passed.")
