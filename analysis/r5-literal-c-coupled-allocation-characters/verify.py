from itertools import product
from math import gcd, isqrt

P, A, B = 39929, 1327, 2287
C, rem = divmod(3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*P)
T = P*C
r = isqrt(T)
M = T-r*r
W, remW = divmod(M, 3*A*B)
assert rem == remW == 0 and C.bit_length() == 832 and W.bit_length() == 401
assert gcd(T,M) == gcd(C*W, 3*A*B*P) == 1 and T % 8 == M % 8 == 1
assert all(all(p % d for d in range(2,isqrt(p)+1)) for p in (A,B,P))

def chi(n,p):
    v = pow(n % p,(p-1)//2,p)
    assert v in (1,p-1)
    return 1 if v == 1 else -1

assert [chi(C,p) for p in (3,A,B,P)] == [-1]*4
assert [(chi(3,p),chi(M//p,p)) for p in (A,B)] == [(-1,1)]*2
assert M//3 % 3 == 2

def valunit(n,p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v,n

def same_class(F,D,p):
    v,u = valunit(F,p)
    w,s = valunit(D,p)
    return (v-w) % 2 == 0 and chi(u*s,p) == 1

rows = set()
for eta in (-1,1):
    for e,f,w,a,b,c in product(range(2),repeat=6):
        U = eta*C**f*W**w
        if [chi(U,p) for p in (3,A,B,P)] != [
            (-1)**e, (-1)**(e+a+b), (-1)**(e+a+b+c),
            (-1)**(1+e+a+b+c)
        ]:
            continue
        rows.add((eta,e,f,w,a,b,c))
        D = 3**a*A**b*B**c*W**w
        scale = eta*3*P**e*C**f
        S = (scale*D, scale*(M//D))

        for p,i in zip((3,A,B),(a,b,c)):
            k = 1 if i else 2
            h = 2 if p == 3 else 1
            root = r % p
            for ell in range(1,h+1):
                pe = p**ell
                root += pe*((T-root*root)//pe*pow(2*root,-1,p) % p)
            v,u = valunit(S[k-1],p)
            assert v == h
            x = k*root + p**h*(u*pow(2*k*root,-1,p) % p)
            assert all(same_class(x*x-j*j*T,S[j-1],p) for j in (1,2))

        x,z = (P,1) if e else (1,P)
        assert all(same_class(x*x-j*j*T*z*z,S[j-1],P) for j in (1,2))

        # T is a dyadic square. Use X/Z = sqrt(T)*n/d.
        n,d = {1:(1,4), 3:(14,1), 5:(9,1), 7:(8,1)}[S[0] % 8]
        for j,Dj in enumerate(S,1):
            v,u = valunit(n*n-j*j*d*d,2)
            assert v % 2 == 0 and u % 8 == Dj % 8

assert rows == {((-1)**(w+1),1-f,f,w,a,a,w)
                for f,w,a in product(range(2),repeat=3)}
print(len(rows))  # 8
