from math import gcd, isqrt

X,q,J = 10**12,6912,10**7
lam = 3**5+5**6
n = lam+18013**2*3301
T = n-q*J//3
V,W,a = T-lam,T+q*J-lam,(n-lam)%q
assert X <= T < n <= T+q*J <= 2*X and n%q == 1481
assert (3**5)**8 >= X >= (3**5)**4
assert (5**6)**3 >= X >= (5**6)**2
G = [g for g in range(16700,19001) if gcd(g,q)==1]
A = {(g,m) for g in G for m in range(V//g**2+1,W//g**2+1)
     if (g*g*m-a)%q==0}
B = set()
for g in G:
    r = a*pow(g,-2,q)%q
    lo,hi = ((E-r*g*g)//(q*g*g) for E in (V,W))
    B.update((g,r+q*t) for t in range(lo+1,hi+1))

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def norm(m):
    return any(isqrt(m-y*y)**2 == m-y*y for y in range(isqrt(m)+1))

assert A==B and (18013,3301) in A and prime(18013) and 3301==30**2+49**2
assert (17359,3565) in A and prime(17359) and 3565==5*23*31 and not norm(3565)
assert (16835,3877) in A and not prime(16835) and 3877==31**2+54**2
counts = (len(A),sum(prime(g) for g,m in A),sum(norm(m) for g,m in A),
          sum(prime(g) and norm(m) for g,m in A))
assert counts == (26,8,21,5)
print(n, counts)
