from math import gcd,isqrt
X,t,s=10**9,1594448,32
q,a,l,m=13,1,5659,281
Z,h=q*a*l,(t-s)//4
j=23
r,p=28+m*j,5912+Z*j
assert t==3**13+5**3 and Z==73567 and h==398604
assert m*p+h==Z*r
assert (r,p)==(6491,1697953)
n=4*Z*r+s
assert n==1910093620 and X<n<=2*X and n%216==4
assert gcd(m,a*l*r)==gcd(m,a)==1
assert m==5**2+16**2
assert all(all(y%d for d in range(2,isqrt(y)+1)) for y in (p,q,l,r))
assert p%4==q%4==1 and l%4==r%4==3
assert p**3>X**2 and p**10<=X**7 and q**10>X and q**5<=X
assert (u:=l*r)>0 and l**12>X**5 and r**12>X**5
assert gcd(m*p*Z*r,35)==1
print("Native two-prime line, full gates, actual target",n)
