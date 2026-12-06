from fractions import Fraction as F

def vp(n, p):
    if n == 0:
        return 100
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

p = 11
for h in (1, p, p*p, p**3):
    v = vp(h, p)
    for a in (0, 1):
        for b in (0, 1):
            q = p**(2*max(a,b)+1)
            mass = F(sum(vp(x,p)==2*a and vp(x-h,p)==2*b
                         for x in range(q)), q)
            if a != b:
                want = F(p-1,q) if v == 2*min(a,b) else F(0)
            else:
                want = F(0) if v < 2*a else F(p-(2 if v==2*a else 1),q)
            assert mass == want

for sign in (-1, 1):
    pair = sum(F(1,2)*(1+F(3,4)*z)*(1+sign*F(3,4)*z)
               for z in (-1,1))
    assert pair == 1+sign*F(9,16)
assert F(25,16) < F(157,100)        # 3.14 < pi
assert F(42,43)*F(44,43)**2 == F(81312,79507)

def crt(x,m,y,q):
    return x+m*((y-x)*pow(m,-1,q) % q)

def norm(w,p,k):
    a,b = next((a,b) for a in range(1,p) for b in range(p)
               if (a*a+b*b-w) % p == 0)
    if k == 2:
        a += p*((w-a*a-b*b)//p*pow(2*a,-1,p) % p)
    return a,b

s,t = 3**2352+5**8, 3**3528+5**3536
assert s % 43 == t % 43 == 14 and s % 11 != t % 11
for r in (71,179):
    for dead,live in ((s,t),(t,s)):
        x = crt(31,216,1,7)
        y = crt(162 if r == 71 else 0,216,0,7)
        M = 1512
        for p,k,residue in ((43,1,0),(11,2,dead+11)):
            q = p**k
            w = (residue-live)*pow(49,-1,q) % q
            assert w % p
            a,b = norm(w,p,k)
            x,y,M = crt(x,M,a,q),crt(y,M,b,q),M*q
        x += M*(s+t)
        n = live+49*(x*x+y*y)
        assert n > max(s,t)
        assert (n%216,n%343,n%43) == (r,341,0)
        assert (n-dead)%121 == 11
        assert (n-live)//49 == x*x+y*y

print("exact valuation gates, pair multipliers, and four norm/veto witnesses passed")