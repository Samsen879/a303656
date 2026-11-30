from math import gcd, isqrt, lcm

X,s,t,R = 442368,32,368,432
h = (t-s)//4

def b(x):
    return any(isqrt(x-a*a)**2 == x-a*a for a in range(isqrt(x)+1))

for p,k,q,m in ((5881,29,41,2929),(9929,13,53,2437)):
    u,w,w1 = p*k,p*k+h,q*m
    n = 4*w+s
    assert X < n <= 2*X and n%432 == 4
    assert X//4 < w <= X//2 and X//4 < w1 <= X//2
    assert X**2 < p**3 and p**4 <= X**3 and X < q**4 <= X**3
    assert p%4 == q%4 == 1
    assert all(z%d for z in (p,q) for d in range(2,isqrt(z)+1))
    assert b(k) and b(m)
    g = gcd(k,m)
    print(p,k,q,m,g,w1-w,(w1-w)%R==0,(w1-w)%lcm(R,g)==0)
