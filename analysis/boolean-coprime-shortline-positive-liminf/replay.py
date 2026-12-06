from math import gcd, isqrt

X,n,s,t = 1811939328,2424123940,32,368
rows = ((606030893,1607509,29,13),
        (606030977,2096993,17,17))
assert s == 3**3+5 and t == 3**5+5**3
assert X<n<=2*X and n%432==4
assert 4*rows[0][0]+t == n == 4*rows[1][0]+s
assert gcd(rows[0][0],rows[1][0])==1

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

for u,p,q,z in rows:
    assert X//4<u<=X//2 and gcd(u,210)==1
    assert u==p*q*z and any(isqrt(z-a*a)**2==z-a*a
                            for a in range(isqrt(z)+1))
    assert p%4==q%4==1 and prime(p) and prime(q)
    assert X**2<p**3 and p**10<=X**7
    assert X<q**10 and q**5<=X

u,p,_,_ = rows[0]
v,_,q,_ = rows[1]
k,m = u//p,v//q
assert q*m-p*k==(t-s)//4 and gcd(k,m)==1
print(p,k,q,m,q*m-p*k)
