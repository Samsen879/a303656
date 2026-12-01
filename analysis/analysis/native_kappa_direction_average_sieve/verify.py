from math import gcd, isqrt
from fractions import Fraction

def factors(n):
    n = abs(n)
    p, out = 2, []
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out

rho = Fraction(1)
for p in range(7,4097,4):
    if all(p%d for d in range(2,isqrt(p)+1)):
        rho *= Fraction(p-1,p)
assert rho > Fraction(1,4)

s,t = 3**8+1, 3**10+5**18
h = t-s
assert h%864 == 0 and h%81 != 0
H = h//4
lo,hi = 1400000000000000000,2050000000000000000
zcut = 7

for r,y0,expected in [(71,54,[102,95,92,4]),
                      (179,0,[104,98,94,4])]:
    totals = [0,0,0,0]
    for a in range(193,1000,216):
        for b in range(216000,217000,216):
            if gcd(a,b) != 1:
                continue
            assert (H-b*y0)%216 == 0
            C = (H-b*y0)//216
            xp = C*pow(a,-1,b)%b
            yp = (C-a*xp)//b
            x0,y1 = 216*xp,y0+216*yp
            S = a*a+b*b
            roots = {}
            for sign in (-1,1):
                for p in factors(H+sign*S):
                    if p<7 or p%4 != 3:
                        continue
                    if b%p:
                        z = -(x0+sign*a)*pow(216*b,-1,p)%p
                    else:
                        z = -(y1+sign*b)*pow(-216*a,-1,p)%p
                    if ((x0+216*b*z+sign*a)%p == 0
                        and (y1-216*a*z+sign*b)%p == 0):
                        assert p not in roots
                        roots[p] = z

            def target(k):
                return s+(x0+216*b*k+a)**2+(y1-216*a*k+b)**2

            assert target(51)>hi and target(52)>target(51)
            ks = [k for k in range(51) if lo<target(k)<=hi]
            assert not ks or ks == list(range(ks[0],ks[-1]+1))
            large = 0
            for k in ks:
                x,y = x0+216*b*k,y1-216*a*k
                n = target(k)
                assert n%216 == r and n-t == (x-a)**2+(y-b)**2 > 0
                ps = factors(gcd(x+a,y+b))+factors(gcd(x-a,y-b))
                truth = all(p%4 != 3 for p in ps)
                assert truth == all(k%p!=z for p,z in roots.items())
                small = all(k%p!=z for p,z in roots.items() if p<=zcut)
                large += sum(k%p==z for p,z in roots.items() if p>zcut)
                totals[0] += 1
                totals[1] += small
                totals[2] += truth
            assert large <= sum((len(ks)+p-1)//p for p in roots if p>zcut)
            totals[3] += large
    assert totals == expected
    print(r,totals)
