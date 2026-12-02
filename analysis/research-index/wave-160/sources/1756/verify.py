from math import gcd, isqrt, prod

p = 2956614893
f = (2, 2, 7, 11, 1049, 9151)
def prime(n):
    return n > 1 and all(n%d for d in range(2, isqrt(n)+1))
assert prime(p) and all(map(prime, f)) and prod(f) == p-1
assert pow(3,p-1,p) == 1
assert all(pow(3,(p-1)//q,p) != 1 for q in set(f))

T,b,c = 3**34884,3**46189,3**11305
A,B = (b*b-c*c)//2,(b*b+c*c)//2
F = 185*(T*T+1)
N1,r = divmod(F+306*T,26**2*17)
N2,s = divmod(F-306*T,8**2*17)
assert r == s == 0 and gcd(N1,N2) == 1
assert N1%p == 0 and N1%(p*p) == 7332868641249973441
assert N2%p == 2526348917

def gdiv(x,y,a,b):
    n = a*a+b*b
    u,v = x*a+y*b,y*a-x*b
    return None if u%n or v%n else (u//n,v//n)

L1 = gdiv(13*(T+1),4*(T-1),104,-26)
assert 10522**2+53347**2 == p
assert gdiv(*L1,10522,-53347) is not None
assert gdiv(*L1,10522,53347) is None

P = 353*1093*3557*p
Q1,Q2 = N1//p,N2//(P//p)
assert (Q1%8,Q2%8) == (5,5)
N = N1*N2
h,R = 185**2,(B//153)**2+(A//104)**2
assert R == 3**45216*N
V = isqrt(2*b**4+25)
J = isqrt(V*V-h*R)
L,H = (V-J+h-1)//h,(V+J)//h
assert P*max(Q1,Q2) < L <= H < Q1*Q2
assert 169*N1-16*N2 == 9*T
assert (3615*L)**2 > N*c**4
assert (9*T*c)**2*(49*L+208*N) < (32*330*N2)**2*L
print("PASS", p, Q1.bit_length(), Q2.bit_length())
