from math import gcd

s, t = 3**1176 + 5**8, 3**2352 + 5**3536
assert (t-s) % 196 == 0
J = (t-s)//196
a, b, v, M = 1591087, 195048, 61901373135042, 65016
D, w = 17*37, 191
u, rem = divmod(J-b*v, a)
m = (u+a)**2 + (v+b)**2
n = s+49*m
lo, hi = n-1, n
assert lo < n <= hi and rem == 0
assert (w*w+1)%D == 0 and (u+a-w*(v+b))%D == 0
assert n-t == 49*((u-a)**2+(v-b)**2) > 0
assert (n%216,n%343,n%43) == (71,341,20)
for ell, r in ((5,2),(13,5),(41,9)):
    assert (u+a-r*(v+b))%ell and (u-a-r*(v-b))%ell

b2 = b+M
assert b2%M == b%M and gcd(a,b2) == 1
S = a*a+b2*b2
# A candidate v2 would satisfy (S*v2-J*b2)^2 == disc.
disc = J*J*b2*b2 - S*((J+a*a)**2+a*a*b2*b2-a*a*m)
assert disc%11 == 6
assert all((x*x-disc)%11 for x in range(11))
