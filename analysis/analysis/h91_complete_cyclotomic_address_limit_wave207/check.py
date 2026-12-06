from math import gcd, isqrt

E = 41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112
S = 13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400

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

def labels(x, root, p):
    even = x**8 + 5*x**6 + 7*x**4 + 5*x*x + 1
    odd = root*(x**7 + 2*x**5 + 2*x**3 + x)
    return tuple(s for s in (-1, 1) if (even+s*odd) % p == 0)

M, r = 10*E, 760
assert M % r == (10*S) % r == 0
a, b, H = 56, 325, 43192
A, B, C = 17600*b*b+2*a*b, a*(2*b-a), 356*a*b
assert A+B+C == H*H
rows = []

for p, root, sign, bad_t in ((3041,4528630,1,2682),
                             (4561,217737,-1,1980)):
    assert all(p % j for j in range(2, isqrt(p)+1))
    assert S % p and (E+S*bad_t) % p == 0 and M % p
    m = p*p
    assert root*root % m == 10 and H % p
    u = (19+6*root) % m
    assert pow(u,r,p) == 1
    assert all(pow(u,r//q,p) != 1 for q in (2,5,19))
    assert labels(pow(u,r//40,p),root,p) == (1,)
    carry = pow(u,M,m)
    assert carry % p == 1 and carry != 1

    x, y = eta(M//2,m)
    x2, y2 = eta(M,m)
    G = H*H+(A-B)*x*y*root
    w = sign*G % m
    assert (w*w-H*H*((A+B)*x2+C+(A-B)*y2*root)) % m == 0
    assert 2*G % p
    rows.append((p,root,u))
    print(p, root, r, carry, w)

for k in range(r):
    d = r//gcd(r,k)
    addresses = []
    for p, root, u in rows:
        v = pow(u,k,p)
        assert pow(v,d,p) == 1
        assert all(pow(v,d//q,p) != 1 for q in (2,5,19) if d % q == 0)
        addresses.append(labels(pow(v,d//40,p),root,p) if d % 40 == 0 else ())
    assert addresses[0] == addresses[1]
print("checked all 760 power residues")