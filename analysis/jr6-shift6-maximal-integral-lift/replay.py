#!/usr/bin/env python3
"""Exact class and denominator controls for the shift-6 integral lift."""
from fractions import Fraction
from math import isqrt, lcm, prod

D = 273
T = (4, 3, 5, 4)
I = (1, 0, 0, 1)


def check(test, label):
    if not test:
        raise ValueError(label)


def real_norm(a, b):
    return a*a+a*b-68*b*b


def plus(x, y):
    return tuple(a+b for a, b in zip(x, y))


def scale(x, n):
    return tuple(n*a for a in x)


def times(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c


def real_times_element(u, v, q):
    a, b = q
    return plus(scale(a,u),scale(b,68*v)), plus(scale(a,v),scale(b,u+v))


def two_norms(q):
    a, b = q
    x, y = a
    z, w = b
    g = plus(plus(times(a,a), times(a,b)), scale(times(b,b),-68))
    B = (x*x+y*y+x*z+y*w-68*(z*z+w*w), x*w-y*z)
    return B, g


def matrix_product(A, B, m):
    a, b, c, d = A
    e, f, g, h = B
    return tuple(x % m for x in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


def power(j, m):
    A, B = I, T
    while j:
        if j % 2:
            A = matrix_product(A, B, m)
        B = matrix_product(B, B, m)
        j //= 2
    return A


def residual(j, s, m):
    a,b,_,_ = power(j,m)
    return (70*(a+b)**2+4-s) % m


def main():
    check(isqrt(D)==16 and D < 18**2, "real Minkowski bound below 9")
    check([(x*x-x-68) % 2 for x in (0,1)] == [0,0], "2 split")
    check(all((x*x-x-68) % 5 for x in range(5)), "5 inert")
    for p in (3,7,13):
        check(D % p == 0 and D % (p*p) != 0, ("ramified",p))
    check(real_norm(8,1) == 4 and (8+1) % 2 != 0, "one dyadic ideal squared")
    check(real_norm(10,1) == 42 and (10+1) % 2 != 0, "signed relation at 2,3,7")
    check(17**2>D and 21**2>D, "positive class generators")
    check(real_norm(31,4) == -3, "principal 3 with opposite signs")
    check(8 % 3 not in {x*x%3 for x in range(3)}, "no norm +2")
    check(-8 % 7 not in {x*x%7 for x in range(7)}, "no norm -2")
    check(-4 % 7 not in {x*x%7 for x in range(7)}, "no norm -1")
    print("narrow class relations and independent generators: C2 x C2")

    check(power(2,2) == I and power(1,2) != I, "native control full order two")
    a, b, c, d = power(2,10**6)
    check((a+b,c+d)==(55,71), "native control state")
    W = (35*(a+b)**2-1)//2
    check(W==64**2+221**2, "original sum of two squares")
    good = ((-35,-131),(-4,-17))
    expected = ((13,71),(541,1041))
    check(two_norms(good) == expected, "fixed moving norms")

    controls = (
        # numerator a+b*omega, denominator p, two roots of omega mod p
        (8,1,2,(0,1)),
        (63,8,11,(10,2)),
        (497,64,17,(1,0)),
    )
    for u,v,p,roots in controls:
        check(real_norm(u,v) == p*p, ("prime ratio has norm one",p))
        r,s=roots
        check(all((x*x-x-68)%p==0 for x in roots), ("split roots",p))
        check((u+v*r)%p==0 and (u+v*s)%p!=0, ("selective numerator",p))
        if p==2:
            check(W%2==1 and (26*W)%4==2, "native dyadic target valuation one")
            check(sum(good[0])%2==0 and sum(plus(*good))%2==1, "dyadic branches")
            bad_valuations=(3,-2)
        else:
            check((26*W)%p!=0, ("initial alpha a unit",p))
            bad_valuations=(1,-1)
        frac=real_times_element(Fraction(u,p),Fraction(v,p),good)
        check(two_norms(frac)==expected, ("fractional pair retains both norms",p))
        check(any(x.denominator>1 for pair in frac for x in pair), ("denominator",p))
        repaired=real_times_element(Fraction(u+v,p),Fraction(-v,p),frac)
        check(repaired==good and two_norms(repaired)==expected, ("integral repair",p))
        print(f"J=2, p={p}: fractional branch valuations {bad_valuations}, repaired both norms")
    check(273%11 in {x*x%11 for x in range(1,11)} and 11%4==3, "unramified tau case")
    check(273%17 in {x*x%17 for x in range(1,17)} and 17%4==1, "fully split case")

    primes=(23,59,67,107,139,479)
    M=prod(primes)
    k=lcm(24,58,33,54,140,239)
    j=3770114400360
    check(k==576381960 and M==647722139473 and power(k,M)==power(j,M)==I, "full order control")
    check(all(power(k//p,M)!=I for p in (2,3,5,7,11,29,239)), "full order minimality")
    check(all(residual(j,6,p)==68%p!=0 for p in primes), "six silent seeds")
    check(residual(j,2,211**2)==92*211 and residual(j,10,256)==192, "other native residuals")
    print(f"six-seed-silent control: M={M}, order={k}, J={j}")
    print("PASS")


if __name__ == "__main__":
    main()

