from math import gcd, isqrt

def chi(n):
    a = next(j for j in range(4) if pow(3,j,5) == n%5)
    b = next(j for j in range(4) if pow(6,j,37) == pow(n,9,37))
    return (a+b)%4                 # exponent of i

b,c,T = 3**46189,3**11305,3**34884
A,B = (b*b-c*c)//2,(b*b+c*c)//2
f = 185*(T*T+1)
N1,r = divmod(f+306*T,26**2*17)
N2,s = divmod(f-306*T,8**2*17)
assert r == s == 0 and gcd(N1,N2) == gcd(N1*N2,2*3*13*17*185) == 1
known = (353,1093,3557)
P = 353*1093*3557
Q = N2//P
assert all(N2%p == 0 and N2%(p*p) and chi(p) == 0 for p in known)
assert (N1%1480,N2%1480,Q%1480) == (1393,653,1381)
assert all(p%8 == 5 and chi(p) == 0 for p in (1093,3557))
classes = [n for n in range(1,1480,4) if gcd(n,1480)==1]
plus = {n for n in classes if chi(n) == 2*((n-1)//4)%4}
minus = {n for n in classes if chi(n) == 0}
assert tuple(map(len,(classes,plus,minus,plus&minus,plus|minus))) == (
    288,72,72,36,108
)

R,h = (B//153)**2+(A//104)**2,185**2
assert R == 3**45216*N1*N2
V = isqrt(2*b**4+25)
J = isqrt(V*V-h*R)
lo,hi = (V-J+h-1)//h,(V+J)//h
def inside(d):
    return h*d*d-2*V*d+R <= 0
assert inside(lo) and inside(hi) and not inside(lo-1) and not inside(hi+1)
assert (lo%2**32,hi%2**32) == (3880551174,2156302209)
assert P*max(N1,Q) < lo <= hi < N1*Q
print("PASS", len(plus),len(minus),lo%2**32,hi%2**32)
