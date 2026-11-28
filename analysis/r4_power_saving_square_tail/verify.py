from math import gcd, isqrt

X, q, J = 10**10, 216, 1500000
lam = 3**5 + 5**5
n = lam + 3583**2 * 797
V, W, a = X-lam, X+q*J-lam, (n-lam)%q
assert n % q == 133 and n == 10231800901
G = [g for g in range(3200,4001) if gcd(g,q)==1]
direct = {(g,m) for g in G for m in range(V//g**2+1,W//g**2+1)
          if (g*g*m-a)%q==0}
switched = set()
for g in G:
    r = a*pow(g,-2,q)%q
    lo,hi = ((E-r*g*g)//(q*g*g) for E in (V,W))
    switched.update((g,r+q*k) for k in range(lo+1,hi+1))
assert direct == switched

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))

def norm(m):
    return any(isqrt(m-x*x)**2 == m-x*x for x in range(isqrt(m)+1))

counts = (len(direct), sum(prime(g) for g,m in direct),
          sum(norm(m) for g,m in direct),
          sum(prime(g) and norm(m) for g,m in direct))
assert counts == (30,7,21,4)
assert (3583,797) in direct and prime(3583) and 797 == 11**2+26**2
assert (3229,989) in direct and prime(3229) and not norm(989)
assert (3227,965) in direct and not prime(3227) and norm(965)
print(n, counts)
