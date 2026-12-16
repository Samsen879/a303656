# Replay: python3 -I -B -S code/short_axis_spectrum.py
from math import comb, gcd
from fractions import Fraction as F
from itertools import combinations

def det(a):
    c = [list(map(F, row)) for row in a]
    n = len(c)
    z = F(1)
    for i in range(n):
        j = next((j for j in range(i, n) if c[j][i]), None)
        if j is None:
            return 0
        if i != j:
            c[i], c[j] = c[j], c[i]
            z = -z
        p = c[i][i]
        z *= p
        for j in range(i+1, n):
            r = c[j][i] / p
            if r:
                for l in range(i, n):
                    c[j][l] -= r*c[i][l]
    return z

def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))

def gram(a):
    return det([[dot(u, v) for u in a] for v in a])

def poly(a, y):
    return sum(c*y**i for i, c in enumerate(a))

def mul(a, b):
    return [sum(a[i]*b[k-i] for i in range(len(a)) if 0 <= k-i < len(b))
            for k in range(len(a)+len(b)-1)]

def axis():
    count = windows = 0
    for L in [1, 2, 4]:
        a, b = 9**L, 25**L
        for d in range(2, 6):
            for q in [[1], [-1, 1], [1, 1, 1], [1, -1, -1, 1]]:
                mat = [[[int(j == i+1)-a*int(j == i)] for j in range(d)]
                       for i in range(d-1)]
                mat += [[mul(q, [-b, 1])] + [[0] for _ in range(d-1)]]
                for i in range(d-1):
                    # Add (i+1) times the earlier row to the last.
                    for j in range(d):
                        mat[-1][j][0] += (i+1)*mat[i][j][0]
                for y in range(-2, 5):
                    m = [[poly(r, y) for r in row] for row in mat]
                    assert det(m) == (-1)**(d-1)*(y-b)*poly(q, y)
                mb = [[poly(r, b) for r in row] for row in mat]
                assert all(not dot(row, [a**i for i in range(d)]) for row in mb)
                assert det([row[1:] for row in mb[:-1]]) == 1
                count += 1
            for W in range(2, 9):
                # Projection to the single nonzero channel in the proof.
                c = [[int(j == i+1)-b*int(j == i) for j in range(W)]
                     for i in range(W-1)]
                assert gram(c) == sum(b**(2*i) for i in range(W))
                assert gram(c) >= (b-1)**(2*(W-1))
                windows += 1
    return count, windows

def hankel():
    count = 0
    for m in range(1, 6):
        for eps in [1, -1]:
            for b in [25, 625, 390625]:
                # mod (b-eps)^m the jet of b^j at eps is exact.
                D = (b-eps)**m
                f = [sum(comb(j, k)*eps**(j-k)*(b-eps)**k
                         for k in range(min(j+1, m))) for j in range(48)]
                h = [(f[j+1]-b*f[j])//D for j in range(len(f)-1)]
                assert all((x-b**j) % D == 0 for j, x in enumerate(f))
                assert all((f[j+1]-b*f[j]) == z*D for j, z in enumerate(h))
                assert all(not sum((-eps)**(m-k)*comb(m,k)*f[j+k]
                                   for k in range(m+1)) for j in range(48-m))
                H = lambda l: [[h[i+j+l] for j in range(m)] for i in range(m)]
                assert det(H(0))
                for l in [1, 2, 9, 20]:
                    for z in range(m+1):
                        a = [[h[i+j]+z*h[i+j+l] for j in range(m)] for i in range(m)]
                        assert det(a) == det(H(0))*(1+z*eps**l)**m
                    count += 1
    return count

def height():
    count = jac = 0
    for N in range(3, 10):
        for m in range(1, min(5,N)):
            B = [[comb(j, i) for j in range(N)] for i in range(m)]
            assert det([r[:m] for r in B]) == 1
            # The product of nonzero singular values squared on the block at 1.
            J = gram(B[:-1])*N/gram(B)
            assert 0 < J <= F(32*m**5, N)**(2*(m-1))
            assert gram(B)/gram(B[:-1]) >= 1/J
            jac += 1
            if N > 7:
                continue
            for b in (4, 9, 25):
                C = B + [[b**j for j in range(N)]]
                g = 0
                for t in combinations(range(N), m+1):
                    g = gcd(g, int(det([[row[i] for i in t] for row in C])))
                assert g == (b-1)**m
                assert g*g <= gram(C) <= gram(B)*dot(C[-1],C[-1])
                count += 1
    return count, jac

def params():
    # log L = u, bound ln u and ln 10 by 2.31. All margins increase
    # for u>=10^6. D can be chosen as ceil(exp(L^.248)).
    for u in (10**k for k in range(6, 16)):
        k = len(str(u))-1
        s = F(231,100)
        assert F(u,1000) > (13+6*k)*s
        assert F(5*u,10000) > 5*s
        assert F(5*u,1000) > (10+2*k)*s
        assert F(6*u,1000) > (12+3*k)*s
        assert F(248*u,1000) > 6*s + 2*k*s
        assert F(251*u,1000) > 5*s
        assert F(18*1000*1000, 10**12*u**3) < 1
        assert F(746,1000)+F(247,1000) < 1
        assert F(746,1000)+1-F(499,1000) == F(1247,1000)
    return 10

if __name__ == '__main__':
    print('determinants, windows', axis())
    print('Hankel polynomials', hankel())
    print('indices, Jacobians', height())
    print('parameter tests', params())
