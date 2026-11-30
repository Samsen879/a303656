D, nu, z = 121, 11, 13*5659
U = [u for u in range(D) if u % nu]
w = lambda u: 12 if u % nu else (11 if u == 0 else 0)

for h in (4944, 1320):
    total = 0
    for m in range(D):
        for a in range(D):
            if a % nu:
                inv = pow(z*a, -1, D)
                count = sum(((m*p+h)*inv % D) % nu != 0 for p in U)
            elif m % nu:
                inv = pow(m, -1, D)
                count = sum(((z*a*r-h)*inv % D) % nu != 0 for r in U)
            else:
                continue
            total += w(m)*w(a)*count
    pair = sum(w(u)*w((u+h) % D) for u in range(D)
               if u % nu or (u+h) % nu)
    roots = [r for r in range(nu) if r == 0 or (z*r-h) % nu == 0]
    assert total == len(U)**2 * pair
    print(h, roots, pair, total)

from math import gcd,isqrt
X,t,s,q=10**9,1594448,32,13
for n,p,m,l,r,sig in ((1910093620,1697953,281,5659,6491,3),(1894767556,1637693,289,5861,6217,1)):
    assert X<n<=2*X and n%216==4
    assert (n-t)//4==m*p and (n-s)//4==q*l*r
    assert (n-t)%16==(n-s)%16==4 and gcd(m,l*r)==1
    assert gcd(m*p*q*l*r,35)==1
    assert p**3>X**2 and p**10<=X**7 and q**10>X and q**5<=X
    assert all(all(a%d for d in range(2,isqrt(a)+1)) for a in (p,q,l,r))
    assert p%4==q%4==1 and l%4==r%4==sig
    assert m in (5**2+16**2,17**2)
print("Exact native split and inert controls")
