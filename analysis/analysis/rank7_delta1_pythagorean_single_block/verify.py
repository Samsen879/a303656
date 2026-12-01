from math import gcd, isqrt

def jacobi(a,n):
    a %= n
    s = 1
    while a:
        while a%2 == 0:
            a //= 2
            if n%8 in (3,5):
                s = -s
        if a%4 == n%4 == 3:
            s = -s
        a,n = n%a,a
    return s if n == 1 else 0

def crt(a,p,b,q):
    return (a+p*((b-a)*pow(p,-1,q)%q))%(p*q)

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c = 2370
N = C-c*c
assert rem == 0 and C.bit_length() == 832 and C%16 == 1
u,a = N,pow(2,(N-1)//4,N)
assert (a*a+1)%N == 0
while a*a > N:
    u,a = a,u%a
b = isqrt(N-a*a)
assert a*a+b*b == N and gcd(a,b) == gcd(b*c,C) == 1
k = b*c
assert k%128 == 28 and k%3 == 0 and k%9 != 0
assert jacobi(k,C) == -1

m,n,q = 70225,12144,4
K = 1019979383763855900
p0,p1 = 31,6047
C0 = p0*p1
assert all(p%d for p in (p0,p1) for d in range(2,isqrt(p)+1))
assert p0%16 == p1%16 == 15 and gcd(m,n) == 1
a0,a1,a2 = 265,287,241
assert (m,m+n,m-n) == (a0*a0,a1*a1,a2*a2)
A,B = m*m-n*n,2*m*n
x = m*m+n*n
U,V = A+B,A-B
assert x*x+K*q*q == U*U and x*x-K*q*q == V*V
assert gcd(q,x) == gcd(q*K,C0) == 1 and U*V%C0 == 0
assert K%128 == 28 and jacobi(K,C0) == -1
assert (gcd(U,C0),gcd(V,C0)) == (p0,p1)
r = crt(a2*pow(a0,-1,p0),p0,a1*pow(a0,-1,p1),p1)
s = crt(a1*pow(a0,-1,p0),p0,a2*pow(a0,-1,p1),p1)
assert (r,s) == (142368,63483)
assert (r**4-2)%C0 == (s**4-4*s*s+2)%C0 == 0
assert (r*r+s*s-2)%C0 == 0
print("literal inputs and exact single-factor-support control passed")
