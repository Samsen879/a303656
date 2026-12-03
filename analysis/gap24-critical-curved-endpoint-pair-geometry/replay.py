from collections import Counter
from fractions import Fraction as F
from math import ceil, floor, gcd, isqrt

V = 337
X, H, DELTA = V**96, V**64, V**84
A_GAUSS, B_GAUSS, C_LINE = 4321, 1080, 653
D_GAUSS = A_GAUSS**2+B_GAUSS**2


def crt(s, mod, value, p):
    return s+mod*((value-s)*pow(mod,-1,p) % p)


def top(y, sign):
    x = 2*y-C_LINE
    return A_GAUSS*x-sign*B_GAUSS*y, A_GAUSS*y+sign*B_GAUSS*x


def real_origin(s, t):
    k = (6-2*(s-t))//216
    c = -k*pow(t,-1,s) % s
    b = (k+t*c)//s
    return 2+216*c, 2+216*b


def anchor_mark(s, t, phase, q):
    assert gcd(s,t) == 1 and s > t > 0
    assert (s % 1080,t % 1080) == (659,656)
    assert s % 29 and s % 37
    c0,b0 = real_origin(s,t)
    a = s*s+t*t
    assert s*b0-t*c0 == 6
    def norm(j):
        return a+(c0+j*s)**2+(b0+j*t)**2-12
    initial = {73:46,181:100}[phase]
    j0 = next(j for j in range(initial,initial+540,108) if norm(j) % 5 == 3)
    j = next(j for j in range(j0,j0+540*q,540) if norm(j)*(norm(j)+24) % q == 0)
    m = norm(j)
    c,b = c0+j*s,b0+j*t
    assert (m % 216,m % 5) == (phase,3)
    assert m == (s-b)**2+(t+c)**2 and m+24 == (s+b)**2+(t-c)**2
    z0 = c % 1080
    digit = (c-z0)//1080
    assert digit % s == (-6*pow(t,-1,s)-z0)*pow(1080,-1,s) % s
    zq = (z0+1080*(digit % q)) % q
    wq = (6+t*zq)*pow(s,-1,q) % q
    mq = a+zq*zq+wq*wq-12
    assert mq*(mq+24) % q == 0
    a0 = a+F(36,a)-12
    displacement = F((s*c+t*b)**2,a)
    assert displacement == m-a0
    def disk(y):
        return int(displacement <= y-a0)
    assert disk(m)-disk(m-H) == 1 and disk(m+H)-disk(m) == 0
    return a


def last_parameter(first, step, target):
    def a(y):
        return D_GAUSS*((2*y-C_LINE)**2+y*y)
    lo,hi = 0,1
    assert a(first) <= target
    while a(first+hi*step) <= target:
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if a(first+mid*step) <= target:
            lo = mid
        else:
            hi = mid
    return first+lo*step


def geometric_atom():
    # Verify both integer thresholds by the exact polynomial identity
    # (e(theta)-1) sum e(-theta*n) = e(-theta*A)-e(-theta*B).
    a,b,m,h = 7,36,91,17
    for left_closed,right_closed in ((False,True),(True,False)):
        left = ceil(F(a))-1 if left_closed else floor(F(a))
        right = floor(F(b)) if right_closed else ceil(F(b))-1
        terms = [n for n in range(a,b+1)
                 if (a < n or left_closed) and (n < b or right_closed)]
        assert terms == list(range(left+1,right+1))
        lhs = Counter((h-h*n) % m for n in terms)
        lhs.subtract((-h*n) % m for n in terms)
        rhs = Counter({-h*left % m:1})
        rhs.subtract([(-h*right) % m])
        assert lhs == rhs


def fixture(phase):
    q,qp = 29,37
    assert gcd(D_GAUSS,1080*C_LINE*q*qp) == 1
    y,step = 656,1080
    for value,modulus in ((1,C_LINE),(0,D_GAUSS),(1,q),(1,qp)):
        y = crt(y,step,value,modulus)
        step *= modulus
    y1 = last_parameter(y,step,X//10000)
    Q,u = top(y1,1)
    a = anchor_mark(Q,u,phase,q)
    y2 = last_parameter(y,step,a+H//2)
    Qp,up = top(y2,-1)
    ap = anchor_mark(Qp,up,phase,qp)
    assert F(49,100)*H < ap-a <= F(1,2)*H
    assert gcd(Q*Qp,q*qp) == 1
    assert gcd(Q,Qp) <= F(H,isqrt(X))
    assert (Qp-Q)**2 > X//10**7

    r0 = pow(qp,-1,q)
    rp0 = (r0*qp-1)//q
    d = gcd(Q,Qp)
    k = next(k for k in range(V**32,V**32+4)
             if (q*k+r0) % (Q//d) and (qp*k+rp0) % (Qp//d))
    h,hp = q*k+r0,qp*k+rp0
    assert h % q and hp % qp and F(h,q)-F(hp,qp) == F(1,q*qp)
    assert all(F(50,V**16) < f < F(200,V**16)
               for f in (F(h,q*Q),F(hp,qp*Qp)))
    tau,taup = a+F(36,a)-12, ap+F(36,ap)-12
    r2 = F((hp*q)**2,(h*qp)**2)*F(a,ap)
    J = (F(X,2)+F(1,7), F(X,2)+F(1,7)+V**84)
    assert J[1] < X and tau+H < J[0] and taup+H < J[0]
    for i in (0,1):
        for ip in (0,1):
            s = taup-tau+(i-ip)*H
            assert F(H,3) < abs(s) < 2*H
            numerators = [(1-r2)*(Z-tau+i*H)-s for Z in J]
            assert max(map(abs,numerators)) < 10**5*H
            # Each individual derivative has order H^-1. Their sum with
            # matching signs is a genuine off-stationary control.
            assert all(F(h*h, (1080*q)**2*a)*(H*H)/(Z-tau+i*H) > F(1,10000)
                       for Z in J)
    print(f'phase {phase}: actual anchors, both atoms, four near-resonant offsets and same-sign control')


geometric_atom()
fixture(73)
fixture(181)
assert F(8,3)-2*F(17,20) == F(29,30)
print('PASS: curved endpoint geometry and surviving private-anchor near-resonance')
