from math import gcd, isqrt

X, Y, n = 2**24, 128, 18641891
s, t = 3**4+5**5, 3**10+5**5
a, b, q, r, u, v = 65, 13, 151, 211, 379, 419

def prime(p):
    return all(p%d for d in range(2,isqrt(p)+1))

assert X < n <= 2*X and (n%216,n%7) == (11,2)
assert len({q,r,u,v}) == 4
assert all(p>Y and p%4==3 and prime(p) for p in (q,r,u,v))
assert a == 1**2+8**2 and b == 2**2+3**2
assert (n-s)//9 == a*q*r and (n-t)//9 == b*u*v
g, h = gcd(a,b), (t-s)//9
assert (g,h//g,a//g,b//g) == (13,504,5,1)
assert (u*v+504)%(5*q) == 0
assert sum((i*j)%5==1 and i*j*(504+i*j)%11==0
           for i in range(55) for j in range(55)) == 4*31
print(n,(a,q,r),(b,u,v),g,h//g)

