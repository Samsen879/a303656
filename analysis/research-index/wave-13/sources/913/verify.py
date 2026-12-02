from hashlib import sha256
from math import gcd, isqrt, prod, comb

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert r == 0 and C.bit_length() == 832 and C%8 == 1 and C%3 != 0
assert sha256(str(C).encode()).hexdigest() == (
    '1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2')
assert pow(2,C-1,C) != 1
k = (3*C-3)//4
assert k > (1<<415)*(isqrt(C)+1)
print("literal: one side requires sum(s_i) > 2^414")

def vp(n,p):
    e = 0
    while n%p == 0:
        n //= p
        e += 1
    return e

def match(residue, M, p, t):
    H = p**(t+1)
    return residue + M*((p**t-residue)*pow(M,-1,H) % H)

# Small control N=7*23. Form only this small binomial.
N,p = 161,7
k = (3*N-3)//4
u,A = prod(range(k+1,k+61)),prod(range(k+61,2*k+1))
v,B = prod(range(1,61)),prod(range(61,k+1))
X = comb(2*k,k)
assert A*u == B*v*X and u%p == v%p == 0

M = (N//p)*(A//p**vp(A,p))
out = []
for t in (0,1):
    Q = match(X,M,p,t)
    e = max(1,1+vp(A,p)-vp(B*v,p)-t)
    L = match(1,M,p,e)
    v1 = v*L
    u1,r = divmod(B*v1*Q,A)
    assert r == 0 and u1%N == u%N and v1%N == v%N
    assert A*u1 == B*v1*Q
    out.append(gcd(N,Q))
assert out == [1,7]
print("same block residues, different gcds:",out)
print("C UNKNOWN; literal binomial untouched")
