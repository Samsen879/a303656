from fractions import Fraction as F
from math import gcd, isqrt, prod

def root(n, k):
    lo, hi = 0, 1 << ((n.bit_length()+k-1)//k)
    while hi-lo > 1:
        m = (lo+hi)//2
        if m**k <= n:
            lo = m
        else:
            hi = m
    return lo

def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n)+1))

L, r = 864*65, 7**225
U = r//7
B, primes, p = 1, [], 17
while B < r**5:
    if prime(p):
        B *= p
        primes.append(p)
    p += 2
w = 336613
assert prime(w) and w > max(primes) and (r*B*w-7) % (2*L) == 0
B *= w
a, b = r*B, (r*B+1)//2
q = a*a+b*b
n = root(25*a*a, 3)
X, H = n**3, n*n
assert gcd(a,b) == gcd(r,B) == gcd(a,L) == 1
assert U**50 >= X**3 and r**10 <= X and X < 32*q <= 2*X
assert 13**2000 <= X < 17**2000
assert F(2,3)*F(14,25) == F(28,75)

def count_gate(l, alpha):
    inv = pow(a, -1, l)
    total = 0
    for x in range(l):
        for c in range(l):
            e = (x*c+4)*inv % l
            N = 36*(a*a+x*x)+c*c+e*e-48
            hit = (N-4*alpha)%l == 0 if l in (32,27) else N*(N+96)%l == 0
            total += hit and (l != 32 or c%2 == e%2 == 0)
    return total

for alpha,c0,e0 in ((73,1616,924), (181,5676,3244)):
    v, rem = divmod(a*e0-4-b*c0, L)
    assert rem == 0
    c = c0+L*(v*pow(b,-1,a)%a)
    e = (4+b*c)//a
    m = (36*q+c*c+e*e-48)//4
    assert a*e-b*c == 4 and c%2 == e%2 == 0
    assert m%216 == alpha and m*(m+24)%65 == 0
    counts = [count_gate(l,alpha) for l in (32,27,5,13)]
    assert counts == [64,36,15,48]
    print(alpha, prod(counts))

J = root(X**19,20)
Z, db = 9*q-12+9*J//200, J//(1000*a)
K0, scale = root(X,5), 1 << (4*X.bit_length())
assert X <= 3*Z and Z+H <= X

def slope(b,Y,h):
    Q = a*a+b*b
    D = Y-9*Q+12-F(4,Q)
    assert X < 32*Q <= 2*X and D > 0
    assert 3**20*X**19 < (100*D)**20 < 6**20*X**19
    z = 4*D/Q
    t = isqrt(z.numerator*scale**2//z.denominator)
    lo, hi = F(t,scale), F(t+1,scale)
    A = 4*a*b*((9-F(4,Q*Q))/Q+D/Q**2)
    gam = F(4,Q)-F(8*b*b,Q*Q)
    return h*(gam-A/lo), h*(gam-A/hi)

v = 3*K0//4
v0, v1 = v+int(v%7==0), v//U*U
if v1%r == 0:
    v1 += U

for full,nu in ((True,v0),(True,v1),(False,v0),(False,v1)):
    h = L*nu
    assert h%4 == 0 and nu**5 < X < (2*nu)**5
    step = L*(r if full else U)
    lo, hi = slope(b,Z,h)
    j = ((lo+hi)/(2*step)+F(1,2)).__floor__()
    if not full and j%7 == 0:
        j += 1
    ell = step*j
    assert (ell%r == 0) == full and 2*abs(ell) < a*L
    for Y in (Z,Z+H):
        assert slope(b-db,Y,h)[0] > ell+L*K0
        assert slope(b+db,Y,h)[1] < ell-L*K0
    if full:
        value = r*int(h%r==0)-U*int(h%U==0)
        assert value == (0 if nu==v0 else -U)
        print("Ramanujan", "0" if not value else "-7^224")
    elif h%U:
        print("partial", "0")
    else:
        kappa = pow(B*L,-1,7)
        coeff = [0]*7
        for x in range(1,7):
            coeff[kappa*((ell//U)*x-4*(h//U)*pow(x,-1,7))%7] += 1
        assert coeff == [0,2,1,0,0,1,2]
        print("partial", coeff)
