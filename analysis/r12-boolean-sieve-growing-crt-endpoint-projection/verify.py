from fractions import Fraction as F
from math import isqrt

Z = 2**80
Z += (6-Z) % 7
K, a = 8192, 220
s, t = 3**3+5**19, 3**17+5**21
assert max(s,t) < 432*Z and s % 16 == t % 16 == 8
assert (a-s) % 16 == (a-t) % 16 == 4
assert s % 7 and t % 7 and (a+432*5) % 7 == 0

def prime(p):
    return all(p % d for d in range(2,isqrt(p)+1))

def val(x,p):
    j = 0
    while x % p == 0:
        x //= p
        j += 1
    return j

def atoms(p,r):
    v = val(t-s,p)
    def layer(z,j):
        return [(1,z,p**j),(-1,z,p**(j+1))]
    out = [term for j in range(1,min(v,2*r),2) for term in layer(s,j)]
    if v < 2*r:
        if v % 2:
            out.append((1,s,p**v))
        else:
            for j in range(v+1,2*r,2):
                out += layer(s,j) + layer(t,j)
    return out

low = atoms(7,2)
rho = sum(F(c,d) for c,z,d in low)
g = rho/(1-rho)
outer = [p for p in range(11,K+1,4) if prime(p)]
weights = {1:F(1)}
for p in outer:
    density = sum(F(c,d) for c,z,d in atoms(p,1))
    gp = density/(1-density)
    weights.update({d*p:w*gp for d,w in weights.items() if d*p <= K})
H0 = sum(weights.values())
H1 = sum(w for d,w in weights.items() if 7*d <= K)
G = H0+g*H1

def hit(x):
    return any(x % 7**j == 0 and x % 7**(j+1) != 0 for j in (1,3))

def projected(k):
    fail = sum(F(c*7,d) for c,z,d in low if (a+432*k-z) % 7 == 0)
    count = sum(hit(a+432*j-s) or hit(a+432*j-t)
                for j in range(k % 7,7**4,7))
    assert fail == F(count,7**3)
    return (H0-H1+H1*(1+g)**2*(1-fail))/G**2

assert sum(projected(k) for k in range(7)) == 7/G

def endpoint(z):
    b = z % 7
    return sum(projected(k)-1/G for k in range(b,2*b))

E = endpoint(Z)
assert E == -g*(1+g)*H1/G**2 < 0
assert endpoint(Z+2) == -E > 0
print(432*Z, 432*(Z+2), val(t-s,7))
print(len(outer), len(weights), rho)
print(-E*10**12//1, -E*G*10**12//1)
