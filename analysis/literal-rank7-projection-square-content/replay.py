from math import gcd, isqrt

def jacobi(a,n):
    a %= n
    s = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3,5):
                s = -s
        if a % 4 == n % 4 == 3:
            s = -s
        a,n = n % a,a
    return s if n == 1 else 0

def projected(n, xyz, ell):
    x,y,z = xyz
    u,v,w = ell
    assert x*x+y*y+z*z == n and gcd(z,n) == 1
    assert x*u+y*v+z*w == 0
    S = u*u+v*v
    assert (x*v-y*u)**2 + z*z*(S+w*w) == n*S
    return S,gcd(n,S)

assert 65 == 1**2+8**2
assert projected(65,(2,5,6),(2,4,-4)) == (20,5)
assert (2*pow(4,-1,5))**2 % 5 == 4 and 5 == 2**2+1**2
assert 245 == 14**2+7**2
assert projected(245,(1,10,12),(10,-1,0)) == (101,1)
assert projected(245,(1,10,12),(70,-7,0)) == (4949,49)
assert projected(161,(1,4,12),(4,-1,0)) == (17,1)
assert projected(161,(1,4,12),(28,-7,0)) == (833,7)
assert 161%49 == 14

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem == 0 and C.bit_length() == 832
z = 2370
N = C-z*z
a,b = N,pow(2,(N-1)//4,N)
assert (b*b+1)%N == 0
while b*b > N:
    a,b = b,a%b
x,y = b,isqrt(N-b*b)
assert x*x+y*y+z*z == C and gcd(C,N) == gcd(x,z) == 1
assert (x%z,y%z) == (887,1940)

P = [(-10,40),(60,-3),(50,37),(-70,43)]
assert abs(P[0][0]*P[1][1]-P[0][1]*P[1][0]) == z
assert sum(a*b for a,b in zip(*P[:2])) == -720
out = []
for u,v in P:
    w,rem = divmod(-x*u-y*v,z)
    assert rem == 0
    out.append(projected(C,(x,y,z),(u,v,w)))
assert out == [(1700,1),(3609,1),(3869,1),(6749,1)]

assert (C%8,C%3,C%5) == (1,2,4)
primes = (7,79,39929)
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in primes)
assert [jacobi(C,p) for p in primes] == [1,-1,-1]
R = [m for m in range(120) if m%8==1 and m%3==2 and m%5 in (1,4)]
assert R == [41,89]
K = sorted(m for r in R for m in range(r,1122,120)
           if all(jacobi(m,p)==jacobi(C,p) for p in primes))
assert K == [401,1121]
assert [jacobi(m,N) for m in K] == [-1,1]

print("native projection gcds:", [g for _,g in out])
print("square-content cofactor >= 1121; literal C UNKNOWN")
