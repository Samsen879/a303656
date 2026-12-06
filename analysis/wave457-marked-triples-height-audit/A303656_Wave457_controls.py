#!/usr/bin/env python3
"""Bounded original-label controls for the two complete triples and the early pair."""
from math import gcd, isqrt, lcm, prod

PRIMES = (103, 127, 131, 151)
P = prod(PRIMES)
R = (P + 1) // 2
S = 6 * P
G = 2 * S**2
C, U, W = 20186395111860173428050, 696150, 156026934144900
K = C - U * R
EXPONENTS = ((C, C), (K + U, U), (K, U + W))
MARK_MODULI = (512, 243, *(p**3 for p in PRIMES))
ANCHOR_READS = (128, 198, 0, 127**2, 0, 0)
EARLY_DIGITS = ((85, 40), (1, 122), (15, 70), (30, 36))


def exact(n, d):
    q, r = divmod(n, d)
    assert r == 0
    return q


def label(i, m):
    a, b = EXPONENTS[i]
    return (pow(3, a, m) + pow(5, b, m)) % m


def delta(i, m):
    return exact((label(0, G * m) - label(i, G * m)) % (G * m), G)


def gap(m):
    return (delta(2, m) - delta(1, m)) % m


def gaussian_norm(a, b):
    return (S * (a + b))**2 + (S * (a - b))**2


def crt(pairs):
    x, period = 0, 1
    for residue, m in pairs:
        t = (residue - x) * pow(period, -1, m) % m
        x += period * t
        period *= m
    return x, period


def check_marks(anchor, early1, early2):
    assert tuple(anchor(m) % m for m in MARK_MODULI) == ANCHOR_READS
    for p, digits in zip(PRIMES, EARLY_DIGITS):
        m = p**3
        for i, early, d in zip((1, 2), (early1, early2), digits):
            assert early(m) % m == d * p**2
            assert (early(m) - anchor(m)) % m == (label(0, m) - label(i, m)) % m


def diagonal():
    q, r = 1591, 445932687443
    assert C % 2 == 0 and gcd(r, 30 * P) == 1
    assert gap(2 * q) == q

    def u(factor, m):
        return exact(exact(gap(2 * factor * m), factor) - factor, 2) % m

    def constant(m):
        return (u(q, m)**2 - delta(1, m)) % m

    def offset(m):
        return 4 * r * pow(5, C // 2, m) % m

    assert constant(64) == 0 and offset(8) == 4
    assert (4**2 - constant(64) - offset(64)**2) % 64 == 0
    assert 5198532848**2 % r == constant(r) == 165260222398

    # Digit-by-digit lifting deliberately differs from the committed
    # doubling implementation. The unit derivative supplies all further digits.
    x5, modulus = 1, 5
    assert constant(modulus) == 1
    for _ in range(95):
        nxt = modulus * 5
        error = exact(constant(nxt) - x5*x5, modulus)
        digit = error * pow(2*x5, -1, 5) % 5
        x5 += digit * modulus
        modulus = nxt
        assert x5*x5 % modulus == constant(modulus)
    table = {8:(4,0), 27:(1,1), 103:(0,0), 127:(0,33), 131:(0,0), 151:(0,0)}
    x, period = crt([(a, m) for m, (a, _) in table.items()] +
                    [(5198532848, r), (x5, modulus)])
    assert period == 8 * 27 * P * r * modulus
    for m,(a,b) in table.items():
        assert x % m == a
        if m != 8:
            assert gcd(2 * offset(m),m) == 1
            assert (x*x - constant(m) - offset(m)**2-2*offset(m)*b) % m == 0

    physical_table = {m: table[base] for m, base in zip(MARK_MODULI, (8, 27, *PRIMES))}
    def anchor(m):
        return gaussian_norm(*physical_table[m])
    def early(i, m):
        _,y = physical_table[m]
        return gaussian_norm(u(q, m) + (i-1)*q, y + offset(m))
    check_marks(anchor,lambda m:early(1,m),lambda m:early(2,m))
    for m in MARK_MODULI:
        a,y=physical_table[m]
        assert (a*a+delta(1,m)-u(q,m)**2-offset(m)**2-2*offset(m)*y)*G % m == 0
    bad = (delta(1,131)-u(1,131)**2) % 131
    assert bad == 110 and pow(110,65,131) == 130
    assert pow(130,65,131) == 130
    print("765 all six original markers; q=1 requires nonsquare B²=110 mod 131")


def early_pair():
    # These are normalized input coordinates modulo the six physical reads.
    rows=((64,4,2,52),(27,11,11,4),(103,1,1,14),
          (127,11,11,98),(131,60,58,98),(151,27,26,130))
    L,P0=crt([(a,m) for m,a,_,_ in rows]+[(0,529)])
    choices=[]
    for y23 in (0,4):
        Y,M=crt([(b,m) for m,_,b,_ in rows]+[(y23,529)])
        assert M==P0==236531289143232
        assert L%2==Y%2==0 and gap(2)==1
        def xmod(m):
            return exact((gap(2*m)-1-L*L+Y*Y)%(2*m),2)
        def early1(m):
            return gaussian_norm(xmod(m),Y)
        def early2(m):
            return gaussian_norm(xmod(m)+1,L)
        for m,a,b,x in rows:
            assert (L%m,Y%m,xmod(m))==(a,b,x)
        check_marks(lambda m:early1(m)-label(0,m)+label(1,m),early1,early2)
        choices.append((Y,(xmod(529)**2+Y*Y-delta(1,529))%529))
    assert L==178906780665668
    assert choices==[(203254117135490,262),(125453655300098,276)]
    assert gcd(G,23)==1 and 262%23 and 276==12*23
    print("768 ordinary-height pair template; normalized third remainder at 23²:",*(u for _,u in choices))


def reconstruct(T,k,s,p,q):
    assert (p-q)%2 == 0
    y=exact(p+q,2)-k*s
    v=exact(q-p,2)
    x=exact(T-1-s*s,2)-s*y
    return x,y,v


def primitive():
    p,s,k,period=45086,491678100994,19329884290578324,40318524394373376
    limb=64*27*P
    m=2*p*limb
    assert period==m and s%2==0 and gap(2)==1
    assert k%22543==22542 and s%22543==9383
    assert (2*(s%22543)**2+delta(1,22543)-gap(22543)+2)%22543==0

    def d(k0):
        return (delta(1,m)+k0*(gap(m)-1)+k0*k0+k0*(k0-1)*s*s)%m
    q=exact(d(k),p)
    assert q%2==0 and d(k+period)==d(k)
    x,y,v=reconstruct(gap(2*limb),k,s,p,q)
    anchor = gaussian_norm(x+k,v)
    early1 = gaussian_norm(x,y)
    early2 = gaussian_norm(x+1,y+s)
    vals = (anchor, early1, early2)
    check_marks(lambda _:anchor,lambda _:early1,lambda _:early2)
    for i in (1,2):
        for m in MARK_MODULI:
            assert (vals[i]-vals[0])%m==(label(0,m)-label(i,m))%m
    print("774 full triple template, p=45086 and q even; six original markers checked")


def factor_sum_cut(N,h1,T,k,s,G):
    A=exact(T-1-s*s,2)
    den=1+s*s
    square_budget=4*(den*(N-h1)-G*A*A)
    if square_budget<0:
        return None
    radius=isqrt(square_budget//G)
    center=2*k*s*den+2*s*A
    return -(-(center-radius)//den),(center+radius)//den


def factor_sum_control():
    # A small exact boundary test for the formula, not a native witness.
    h1,H,T,k,s,G=30,40,11,1,2,2
    p,q=2,8
    D=exact(H-h1,G)+k*(T-1)+k*k+k*(k-1)*s*s
    assert D==p*q==16
    x,y,v=reconstruct(T,k,s,p,q)
    norms=((x+k)**2+v*v,x*x+y*y,(x+1)**2+(y+s)**2)
    assert (H+G*norms[0],h1+G*norms[1],h1-G*T+G*norms[2])==(66,)*3
    lo,hi=factor_sum_cut(66,h1,T,k,s,G)
    assert (lo,hi)==(3,10) and p+q==hi
    assert factor_sum_cut(65,h1,T,k,s,G)==(3,9)
    z=17
    assert z*z-4*D==15**2 and z%2==1
    # Signed zero-product example, with delta=1 and k=-1.
    k,H,p,q=-1,32,-2,0
    D=exact(H-h1,G)+k*(T-1)+k*k+k*(k-1)*s*s
    assert D==p*q==0
    x,y,v=reconstruct(T,k,s,p,q)
    assert (H+G*((x+k)**2+v*v),h1+G*(x*x+y*y),
            h1-G*T+G*((x+1)**2+(y+s)**2))==(34,)*3
    print("774 factor-sum control: z=10 included at N=66 and excluded at N=65; signed D=0 passed")


def height_comparisons():
    q,r,s=1591,445932687443,491678100994
    period=40318524394373376
    norm=1+s*s
    M=64*27*P*529
    assert C==W*R+U and 0<K<K+U<C and 2*(U+W)<K-1
    assert 6*K>5*C and C>4200 and K>1000
    # 5<3² gives 3^K < GT < 3^(K+U) from the original two gaps.
    # These short-power comparisons certify the subsequent height inequalities.
    assert 243**2>3*125**2 and 3**100>8*q*q*G
    assert 243**1000>256*norm*G*125**1000
    assert 3**1000>16*G*norm*(period+45086+1)
    assert 243**1000>32*G*125**1000
    assert 5**1000>2*10**4*M**6*3**1000
    assert 3**1000>10**4*M*M*G
    assert 15**4*4*G*M**6<10**112 and 25**250>10**28*3**250
    J=27*P
    diagonal_cap=2+G*((1+8*r*J)**2+(2*J+8*r*J*J+2*r+1)**2)
    assert diagonal_cap<10**84 and C>(10**84).bit_length()
    primitive_cap=period//45086+3
    assert 1+(1+s*primitive_cap)**2+primitive_cap**2<10**30*G
    print("height inequalities: fixed q=1591 fails ordinary height; fixed primitive s fails n≤2H")


if __name__=="__main__":
    diagonal()
    early_pair()
    primitive()
    factor_sum_control()
    height_comparisons()
