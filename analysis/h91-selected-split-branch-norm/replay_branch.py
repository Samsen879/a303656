from math import gcd, lcm

B, G = (39480499, 12484830), (7969, 2520)
S = lcm(4760034221002200000, 99)
rows = [
    (6367, 136817663614266234600099, 10995679050515117110960, 6368, 1),
    (6367, 136817663614266234600099, 14859089425478202632110960, 6368, 2),
    (199, 99, 35101060, 99, 1),
    (199, 99, 35101060 + 165*S, 99, 2),
]

def mul(a, b, d, M):
    x, y = a
    z, t = b
    return (x*z+d*y*t) % M, (x*t+y*z) % M

def pw(a, n, M):
    z = (1, 0)
    while n:
        if n & 1:
            z = mul(z, a, 10, M)
        a = mul(a, a, 10, M)
        n //= 2
    return z

def vp(x, p, cap):
    for e in range(cap):
        if x % p:
            return e
        x //= p
    return cap

def dick(k, M):
    t = (-178, 40)
    x, y = (2, 0), t
    for bit in bin(k)[2:]:
        a, b, c = [mul(u, v, -11, M) for u, v in ((x,x), (x,y), (y,y))]
        a, b, c = (a[0]-2,a[1]), (b[0]+178,b[1]-40), (c[0]-2,c[1])
        x, y = (a,b) if bit == "0" else (b,c)
    return x

for p, j, n, order, w in rows:
    M = p**8
    b = n % (16*p if p == 6367 else p)
    k = order // gcd(order, 2*((n-b)//p))
    A = tuple(x*pow(31,-1,M) % M for x in G)
    D = pw(mul(pw(A,2*j,M), pw(B,2*b,M), 10, M), k, M)
    a, h = dick(k, M)
    H = 2*D[0] - a
    R = (H*H + 11*h*h) % M
    D2 = pw(D, 2, M)
    L, J = vp(R,p,8), vp(2*H,p,4)
    c = min(vp(D2[0]-1,p,2), vp(D2[1],p,2))
    assert pw(B,order,p) == (1,0)
    divisors = (2,199) if p == 6367 else (3,11)
    assert all(pw(B,order//q,p) != (1,0) for q in divisors)
    assert pw(B,p*order,p**3) == (1, (1307 if p == 6367 else 16)*p*p)
    if p == 6367:
        assert k == 199 and (L,J,c) == (w,0,0)
        assert R % p**3 == (73786838283,95225380461)[w-1]
    else:
        assert k == 99 and (L,J,c) == (3+w,2,1)
    _, y = mul(pw(G,j,M), pw(B,n,M), 10, M)
    d = pow(31,2*j,M)
    assert vp(4*y**4 + 36*d*y*y + 125*d*d,p,3) == w
print("PASS scalar receipts 6367 and 199")

P = (1,356,49286,356,1)
one, X = (1,0,0,0), (0,1,0,0)

def poly(a, b, M):
    c = [0]*7
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    for i in range(6,3,-1):
        for j, x in enumerate(P[:4]):
            c[i-4+j] -= x*c[i]
    return tuple(x % M for x in c[:4])

def scalar_norm(f, M):
    f0, f1, f2, f3 = f
    u, v = (f0-f2,-f3), (f1-49285*f3,f2-356*f3)

    def qprod(a, b):
        x, y = a
        z, t = b
        return (x*z-49284*y*t) % M, (x*t+y*z-356*y*t) % M

    a, b = qprod(u,u)
    c, d = qprod(v,v)
    e, g = qprod(u,v)
    a, b = a+c-49284*g, b+d+e-356*g
    return (a*a-356*a*b+49284*b*b) % M

p = 199
for s, expected in ((2, ((15721,23880),(0,0))),
                    (3, ((1243352,1172309),(3286883,4593716)))):
    M = p**s
    rt = 36887
    rt = (rt-(rt*rt-10)*pow(2*rt,-1,p*M)) % (p*M)
    assert (rt*rt-10) % (p*M) == 0
    depth = pow(B[0]+B[1]*rt,99*p**(s-1),p*M)
    assert depth % M == 1 and depth != 1
    for (_,j,n,order,w), pair in zip(rows[2:],expected):
        t, b = divmod(n,p**(s-1))
        assert gcd(2*t,order) == 1
        Xk = one
        for _ in range(order):
            Xk = poly(Xk,X,M)
        for root, z, want in zip((rt,-rt),(32,56),pair):
            A = (G[0]+G[1]*root)*pow(31,-1,M) % M
            Bs = (B[0]+B[1]*root) % M
            assert pow(A,2*j,p)*pow(Bs,2*n,p) % p == z
            assert sum(a*z**i for i,a in enumerate(P)) % p == 0
            D = pow(pow(A,2*j,M)*pow(Bs,2*b,M),order,M)
            f = (Xk[0]-D,) + Xk[1:]
            assert scalar_norm(f,M) == 0
            q = list(P[1:])
            for i in (2,1,0):
                q[i] += z*q[i+1]
            inv = pow(sum(a*z**i for i,a in enumerate(q)),-1,p)
            e = tuple(a*inv % M for a in q)
            for _ in range((s-1).bit_length()):
                e = poly(poly(e,e,M),tuple(3*b-2*a for a,b in zip(e,one)),M)
            f = poly(e,(f[0]-1,)+f[1:],M)
            assert scalar_norm((f[0]+1,)+f[1:],M) == want
            assert vp(want,p,s) == w
print("PASS selected 199 contacts")

