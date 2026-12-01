from fractions import Fraction as F
from math import gcd


def gaussian(x, j, k, t, D, E, expected7):
    assert 169*x*x+t*t >= D*D and j*j+k*k >= E*E
    P, Q = (13*x)**2+t*t, j*j+k*k
    assert P%(D*D)==Q%(E*E)==0 and gcd(D,E)==1
    X, Y = E*E*(P//(D*D)), D*D*(Q//(E*E))
    assert X*Y == P*Q
    U, rem = divmod(X+Y,26)
    assert rem==0 and (U%64,U%3)==(27,2)
    a, s, d, t0 = F(x*E,D), F(k*D,E), F(j*D,13*E), F(t*E,D)
    B, C = a*s+d*t0, d*t0-a*s
    assert B.denominator == C.denominator == 1
    assert 25+B*B < 25+U*U <= 2*(25+B*B)
    center = ((3*s+2*t0-13*(3*a+2*d))/26,
              (-2*s+3*t0-13*(-2*a+3*d))/26)
    w, z = center
    wa, za = w+3*a, z-2*a
    wd, zd = w+2*d, z+3*d
    minus = (2*(w*(wa+wd-w)-z*(za+zd-z)), 2*(w*(za+zd-z)+z*(wa+wd-w)))
    plus = (2*(wa*wd-za*zd), 2*(wa*zd+za*wd))
    I, T, g = 2*(k*t-13*x*j), x*j, Y-X
    assert T%13 == 0
    assert all(v.denominator == 1 for v in (*minus,*plus))
    assert (338*minus[0],338*minus[1]) == (5*g+12*I,-12*g+5*I)
    assert (338*plus[0],338*plus[1]) == (5*g+12*(I+52*T),-12*g+5*(I+52*T))
    assert (Y-X-268*I)%338 == 0
    assert (X*Y-X*X-268*I*X)%338 == 0
    norms = [U*U-int(h)**2 for h in (B,C)]
    assert norms == [sum(v*v for v in zz) for zz in (minus,plus)]
    for h, R, want in zip((B,C),norms,expected7):
        e = 0
        while R%7**(e+1) == 0:
            e += 1
        assert e == want
        for m in (7,49,343):
            r = X%m
            lift = ((X*Y+r*r)**2-676*int(h)**2*r*r)%m
            gap = (g*g+4*X*Y-676*int(h)**2)%m
            assert (gap == 0) == (R%m==0)
            if gcd(m,r)==1:
                assert (lift == 0) == (R%m==0)
        if X%7==0:
            assert X*Y%7==0 and R%7!=0
    return X, Y, I, tuple(map(int,minus)), tuple(map(int,plus))


X, Y, I, minus, plus = gaussian(4,897,846,99,1,5,(0,0))
assert (X,Y,minus,plus) == (312625,60813,(-1090,10038),(5534,12798))
assert (5*(X-Y)+12*I)%338 == 20
assert (X*Y-Y*Y-268*I*Y)%338 != 0
assert gaussian(6,637,72,633,1,1,(0,0)) == (406773,410953,-8220,(-230,-270),(6826,2670))
assert gaussian(6,117,36,89,1,1,(2,0))[:3] == (14005,14985,-11844)
assert gaussian(1,390,15,348,1,1,(0,2))[:3] == (121273,152325,300)
assert gaussian(7,312,129,294,1,1,(0,0))[:3] == (94717,113985,19068)

# The frozen literal exponents and one declared allocation. Work solely modulo
# scaled denominators. No factor search or large-height check is required.
N = 338*7*11
x, j = 104, 39
Knum = pow(3,92378,208*N)-pow(3,22610,208*N)
tnum = pow(3,92378,6*N)+pow(3,22610,6*N)
assert Knum%208==tnum%6==0
K, t = (Knum//208)%N,(tnum//6)%N
P,Q = (13*x)**2+t*t,j*j+K*K
M,I = P*Q,2*(K*t-13*x*j)
assert (K,t,M%N,I%338)==(21028,9285,8189,250)
phase = {r for r in range(338) for s in range(338)
         if (r*s-M)%338 == 0 and (5*(s-r)+12*I)%338 == 0
                              and (-12*(s-r)+5*I)%338 == 0}
assert phase == set(range(1,338,26))
rows = (20748,45220,13260,184756,15708,20020,12540)
keep = {}
for p in (7,11):
    assert p%4==3 and all(p%d for d in range(2,p))
    keep[p] = set()
    for r in range(p):
        for s in range(p):
            if (r*s-M)%p != 0:
                continue
            assert r and s
            U = (r+s)*pow(26,-1,p)%p
            if all((U*U-pow(3,e,p))%p for e in rows):
                keep[p].add(r)
    assert keep[p] == {r for r in range(1,p)
                      if all(((M+r*r)**2-676*pow(3,e,p)*r*r)%p for e in rows)}
assert keep == {7:{1,6},11:{2,3,4,7,8,9}}
assert len(phase)*len(keep[7])*len(keep[11])==156 and len(phase)*6*10==780
assert P%7==3
print("PASS: same-target signed swap, independent Gaussian products, both one-sided v7=2 failures")
print("PASS: actual nonunit false-rejection control; gap repairs it")
print("PASS: literal D=13 chart 156/780 local branches; left class X=3 mod 7 rejected")
