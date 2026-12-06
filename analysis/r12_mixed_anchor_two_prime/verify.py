from math import isqrt

def val(n, p):
    assert n > 0
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

M = 77**2
assert pow(3, 2310, M) == pow(5, 2310, M) == 1
counts = []
for k in (0, 1, 2, 16):
    c, d = 29 + 2310*k, 62 + 4620*k
    A, B, R, S = [3**(c+i) + 5**(d+j)
                  for i, j in ((0,0), (2,1), (1,4), (3,2))]
    assert [(t % 49, t % 121) for t in (A,B,R,S)] == [
        (44,40), (44,40), (37,28), (32,73)]
    X = 5**(2*d+8)
    assert 3**(4*(c+3)) <= X <= 3**(8*c) and X <= 5**(3*d)
    assert max(A,B,R,S) < 2*isqrt(X) < X and (B-A) % (2*M) == 0
    K = (B-A)//(2*M) + 1
    j = (K + isqrt(2*((X-A)//M)-K*K))//2
    f = lambda u: A + M*(u*u+(K-u)**2)
    assert f(j) <= X < f(j+1)
    good = [u for u in range(j+1,j+78)
            if all((u*u+(K-u)**2) % p
                   and ((u-1)**2+(K-u-1)**2) % p for p in (7,11))]
    counts.append(len(good))
    u = good[0]
    v, n = K-u, f(u)
    assert X < n < 2*X and n-B == M*((u-1)**2+(v-1)**2)
    assert [(val(n-t,7),val(n-t,11)) for t in (A,B,R,S)] == [
        (2,2), (2,2), (1,0), (0,1)]
    z = isqrt((X-S)//121-4)+1
    z += (24-z) % 49
    N = S + 121*(z*z+4)
    assert X < N < 2*X and (N-n) % (49*11) == 0
    assert (N-A) % 121 == (N-B) % 121 == 33
    assert (N-R) % 49 == 7
    if k == 0:
        print(u, v)
assert counts == [77, 60, 77, 77]
print(counts)
