from math import isqrt

X, q, r, a = 2**24, 619, 643, 5
s = 3**4 + 5**5
m = a*q*r
n = s + 9*m

def prime(p):
    return all(p % d for d in range(2,isqrt(p)+1))

assert X < n <= 2*X and (n%216,n%7,m%24) == (11,5,5)
assert prime(q) and prime(r) and q%4 == r%4 == 3
assert q**8 > X**3 and r**8 > X**3  # alpha = 3/8
assert a == 1**2 + 2**2 and m%(q*q) and m%(r*r)
print(n,s,m,q,r)

