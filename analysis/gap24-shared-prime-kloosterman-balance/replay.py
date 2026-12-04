from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, prod

def prime(n):
    return n == 2 or n > 2 and n % 2 and all(
        n % d for d in range(3, isqrt(n)+1, 2))

s = 11
for a in range(1, s):
    for b in range(1, s):
        z = Counter((x-y) % s for x in range(1, s) for y in range(1, s)
                    if (a*y-b*x) % s == 0)
        assert [s*(z[i]-z[s-1])-(i==0) for i in range(s-1)] == [
            s*s*(a==b)-s-1] + [0]*(s-2)

M, p, n = 216*169, 524287, 2053
X, H, Z = 27*n**30, 9*n**20, 12*n**30
u = prod(t for t in range(17, 68) if prime(t))
ts = [191413165564433, 191891629880633]
assert prime(p) and X**7 <= p**125 <= 2**125*X**7
assert all(prime(t) for t in (465679, 4159147))
for t, fs in zip(ts, [(2,2,2,2,7,7,465679,p), (2,2,2,11,p,4159147)]):
    assert prod(fs) == t-1
    assert any(pow(a,t-1,t)==1 and all(gcd(pow(a,(t-1)//r,t)-1,t)==1
               for r in set(fs)) for a in range(2,100))

vs = [u*t for t in ts]
assert vs[0] % p == vs[1] % p
h = M*p*vs[0]*n**15//(32*H)
h += h%p == 0
lo, hi = F(54,100)*h*n**3, F(55,100)*h*n**3
assert hi-lo > 2*p
for v in vs:
    q = p*v
    assert q%M == 1 and (4*q)**5 >= 5**5*X**2 and (50*q)**5 <= 63**5*X**2
    for sign in (-1,1):
        for r, edge in [(F(1,2),lo), (F(3,5),hi)]:
            c = q*r
            Q = c*c+q*q
            D = (4*Z+48)/Q-1-576/Q**2
            A = sign*h*24*(q*q-c*c)/Q**2
            R = h*q*c*((4*Z+48)/Q**2-1152/Q**3)
            assert D>0 and R>0 and edge>A
            assert (R*R < (edge-A)**2*D) == (r==F(1,2))

    c = 1+M*((pow(2*v,-1,p)-1)*pow(M,-1,p)%p)
    c += M*p*((11*q-20*c+20*M*p-1)//(20*M*p))
    while gcd(c,q)>1:
        c += M*p
    assert c%M == 1 and pow(v*c,-1,p)==2 and q<=2*c and 5*c<=3*q
    j = (c-1)//M
    for alpha, b0 in [(73,199),(181,37)]:
        t = (-24*pow(c,-1,q)-b0)*pow(M,-1,q)%q
        for ell in (0, int(lo)+1, int(lo)+p):
            assert ((h*t+ell*j)*pow(v,-1,p) + 48*h*pow(M,-1,p)
                    -ell*pow(2*v*v*M,-1,p)+pow(M*v,-1,p)*(h*b0+ell))%p == 0
        b = b0+M*t
        def level(x):
            a = (24+x*c)//q
            assert a*q-x*c==24
            return F((a-q)**2+(x+c)**2,4)
        for sign in (-1,1):
            x = b+M*q*((sign*6*n**15-b+M*q-1)//(M*q))
            m = level(x)
            assert m%216==alpha and m%13==0 and m%169 and X<=3*(m-H-1) and m<X
            assert sign*((24+x*c)//q*c+x*q)>0
            assert level(x-sign*M*q)<m-H-1<m+H<level(x+sign*M*q)
            assert [int(a<m<=a+H) for a in (m-H-1,m-H,m-1,m)]==[0,1,1,0]
print("Exact Gram, common stationary band, shared CRT phase, and 8 native atoms.")
