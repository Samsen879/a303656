from fractions import Fraction as F
from math import gcd, isqrt

z, y, D, cut = map(F, (".120", ".291", ".480", ".430"))
assert z+3*y > F(".990") and 4*z == D < F(".481")
def kernel(v):
    return 1/(v*min(3,(D-v)/z))
I = sum(max(kernel(F(j,1000)), kernel(F(j+1,1000)))/1000
        for j in range(120,291))
K = z*(cut-z-y)**2/(2*(D-cut)*z*y)
assert F(13,48)-I/2 > F(".079")
assert K < F(1,75) and F(".079")-F(1,75) > F(".065")
print(I*10**6//1, K*10**6//1)

X = 2**67
s, t = 3**4+5**5, 3**10+5**5
C, h = 557*1087, (s-t)//9
def prime(n):
    return n > 1 and all(n%d for d in range(2,isqrt(n)+1))

for r1,r2,fs in [(727,67947191383,(3323,84731,133519)),
                 (743,56245202327,(10091,13553,232549))]:
    R = 29*15889*r1
    a,b,c = fs
    U,V = C*a, b*c
    n = s+9*U*V
    assert a<b<c and all(map(prime,(*fs,r1,r2)))
    assert gcd(C,R)==gcd(C*R,h)==1
    assert R*r2-U*V==h and U*V%R==(-h)%R
    assert X<n<=2*X and (n%216,n%7)==(11,2)
    assert (X-t)//(9*R)<r2<=(2*X-t)//(9*R)
    print(R,U,V,n)
