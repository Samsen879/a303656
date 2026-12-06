from math import gcd, isqrt

def jacobi(a,n):
    s = 1
    a %= n
    while a:
        while a%2 == 0:
            a //= 2
            if n%8 in (3,5):
                s = -s
        if a%4 == n%4 == 3:
            s = -s
        a,n = n%a,a
    return s if n == 1 else 0

def chi16(n):
    return {1:1, 7:-1, 9:-1, 15:1}[n%16]

def control(m,n,q,p,l):
    assert all(z%d for z in (p,l) for d in range(2,isqrt(z)+1))
    C = p*l
    assert gcd(m,n) == 1 and (m-n)%2 == 1
    A,B = m*m-n*n,2*m*n
    K,rem = divmod(2*A*B,q*q)
    assert rem == 0 and K%128 == 28 and gcd(2*K*q,C) == 1
    x = m*m+n*n
    U,V = A+B,A-B
    assert x*x+K*q*q == U*U and x*x-K*q*q == V*V
    assert (gcd(U,C),gcd(V,C)) == (p,l)
    assert (jacobi(K,p),jacobi(K,l),jacobi(K,C)) == (-1,1,-1)
    assert jacobi(m*(m+n),C) == chi16(C)*jacobi(m*n,l)
    assert jacobi(m*(m-n),C) == chi16(C)*jacobi(-m*n,p)
    return C

C,rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
c = 2370
N = C-c*c
assert rem == 0 and C.bit_length() == 832 and C%16 == 1
u,a = N,pow(2,(N-1)//4,N)
assert (a*a+1)%N == 0
while a*a>N:
    u,a = a,u%a
b = isqrt(N-a*a)
assert a*a+b*b == N and gcd(a,b) == gcd(b*c,C) == 1
P = 669637
assert all(P%d for d in range(2,isqrt(P)+1))
assert b%P == 0 and b%(P*P) != 0 and c%P != 0
assert (b*c)%128 == 28 and jacobi(b*c,C) == jacobi(P,C) == -1
assert chi16(C) == 1

for m,n,q,p,l,signs in [
    (4261,780,2,151,7,(-1,-1,1)),
    (593,368,4,7,191,(-1,1,-1)),
]:
    M = control(m,n,q,p,l)
    assert all(isqrt(z)**2 == z for z in (m-n,m+n))
    assert tuple(jacobi(m,z) for z in (p,l,M)) == signs
    assert tuple(chi16(z) for z in (p,l,M)) == signs

M = control(36,1,2,1367,1223)
assert tuple(jacobi(37,z) for z in (1367,1223,M)) == (-1,-1,1)
print("literal inputs and three exact lift controls passed")

print('exact controls passed')
