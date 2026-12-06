from math import gcd, isqrt

X,s,t,n = 442368,32,368,670468
p,k,q,m = 6701,25,13,12893
assert X<n<=2*X and n%432==4
assert 4*p*k+t == n == 4*q*m+s
assert X//4 < q*m <= X//2 and gcd(k,m)==1
assert X**2<p**3 and p**10<=X**7
assert X<q**10 and q**5<=X
assert all(z%4==1 and all(z%d for d in range(2,isqrt(z)+1))
           for z in (p,q))

def norm(z):
    return any(isqrt(z-a*a)**2==z-a*a for a in range(isqrt(z)+1))

assert norm(k) and norm(m)
v = (p-6)//13
assert p==6+13*v and m==18+25*v
for ell in (7,11):
    roots_p = {j for j in range(ell**2) if (6+13*j)%ell==0}
    roots_m = {j for j in range(ell**2)
               if (18+25*j)%ell==0 and (18+25*j)%ell**2!=0}
    print(v,ell,len(roots_p),len(roots_m),len(roots_p&roots_m))
