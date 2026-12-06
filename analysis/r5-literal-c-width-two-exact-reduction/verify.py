from hashlib import sha256
from math import gcd, isqrt

P = 39929
C, rem = divmod(3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*P)
assert rem == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
T = P*C
r = isqrt(T)
M = T-r*r
W, rem = divmod(M, 3*1327*2287)
assert rem == 0 and W.bit_length() == 401
assert gcd(W*C, 3*1327*2287*P) == gcd(M, T) == 1
assert M*T % 2 == 1 and M*T % 9 in (3, 6)
assert T > 19600 and M > 0
assert all(all(p % d for d in range(2, isqrt(p)+1))
           for p in (1327, 2287, P))
assert P == 100**2 + 173**2

def height(A):
    a, b, c, d = A
    assert abs(a*d-b*c) == 1
    q = (a*a-T*c*c, 2*(a*b-T*c*d), b*b-T*d*d)
    s = (a*a-4*T*c*c, 2*(a*b-4*T*c*d), b*b-4*T*d*d)
    return max(abs(sum(q[j]*s[k-j]
                       for j in range(max(0,k-2), min(k,2)+1)))
               for k in range(5))

s = r + (4*T > (2*r+1)**2)
assert height((1,s,0,1))**2 < 49*T**3
B = {b for z in (r, isqrt(4*T)) for b in range(z-4,z+6)}
rows = sorted((height(A), A) for b in B
              for A in ((1,b,0,1), (b+1,b,1,1)))
h, A = rows[0]
assert len(rows) == 40 and A == (1,r+1,0,1) and rows[1][0] > h
assert ((4*M*T*T).bit_length(), (M*h).bit_length()) == (2120,1697)
print(40, A[1]-r, (4*M*T*T).bit_length(), (M*h).bit_length())
# 40 1 2120 1697
