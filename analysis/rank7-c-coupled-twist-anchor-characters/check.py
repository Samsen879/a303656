from math import gcd, isqrt

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832
P, p, q = 39929, 1327, 2287
T = P*C
a = isqrt(T)
M = T-a*a
W, rem = divmod(M,3*p*q)
assert rem == 0 and W.bit_length() == 401
assert gcd(M,T) == gcd(P,C) == gcd(W,3*p*q) == 1
assert T%24 == 1 and M%8 == 1 and (M//3)%3 == 2
assert C%P != 0 and isqrt(M)**2 != M
for l in (P,p,q):
    assert all(l%d for d in range(2,isqrt(l)+1))
assert pow(2,W-1,W) != 1  # compositeness only

def jacobi(a,n):
    assert n > 0 and n%2
    a,k = a%n,1
    while a:
        while a%2 == 0:
            a //= 2
            if n%8 in (3,5):
                k = -k
        a,n = n,a
        if a%4 == n%4 == 3:
            k = -k
        a %= n
    return k if n == 1 else 0

assert jacobi(M//3,P) == jacobi(3,P) == jacobi(C,P) == -1
assert p%12 == q%12 == 7

def psi(k,l):
    assert gcd(k,3*P*l) == 1
    return jacobi(k,l)*jacobi(k,3)*jacobi(k,P)

assert (psi(q,p),psi(p,q)) == (-1,1)
assert (psi(W,p),psi(W,q)) == (-1,1)
assert (psi(C,p),psi(C,q)) == (-1,-1)
assert (jacobi(3*P,C),jacobi(-P,W)) == (1,1)

def local_square(n,l):
    assert n
    v = 0
    while n%l == 0:
        n //= l
        v += 1
    return v%2 == 0 and (n%8 == 1 if l == 2 else jacobi(n,l) == 1)

s1,s2 = -3*C,-(M//3)*C
assert s1*s2 == M*C*C
for l,x in ((2,3),(3,11),(P,1),(p,1757),(q,8251)):
    assert local_square(s1*(x*x-T),l)
    assert local_square(s2*(x*x-4*T),l)

print("PASS: literal coupled characters and five exact local controls")
