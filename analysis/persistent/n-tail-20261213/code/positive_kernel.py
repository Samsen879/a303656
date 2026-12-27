# OPENBLAS_NUM_THREADS=1 python3 -I -B code/positive_kernel.py
"""Numerical diagnostics for POSITIVE_KERNEL. Uses NumPy. No estimate relies on floats."""
from math import gcd, pi, cos, log
from random import Random
import numpy as np

rng = Random(581)


def fejer():
    tests = cols = bad = 0
    worst = 0.0
    for d in (7, 11, 15, 24, 27, 35, 45, 49):
        for B in (2, 3, 5, 7, 11):
            def dist(x, y):
                return max(min((a-b) % d, (b-a) % d) for a, b in zip(x, y))
            def neg(t):
                return tuple((-a) % d for a in t)
            origin = (0, 0)
            P = {(rng.randrange(d), rng.randrange(d)) for _ in range(90)}
            P = {y for x in P if B*dist(origin, x) >= d for y in (x, neg(x))}
            if not P:
                continue
            M = max(sum(all(B*((a-b) % d) <= d for a, b in zip(x, (u, v)))
                        for x in P) for u in {x[0] for x in P} for v in {x[1] for x in P})
            C = []
            badnum = 0
            for x in sorted(P):
                y = neg(x)
                if x > y:
                    continue
                if B*dist(x, y) < d:
                    j = max(range(2), key=lambda i: min(x[i], d-x[i]))
                    h = -2*cos(2*pi*x[j]/d)
                    z = np.exp(2j*pi*x[j]/d)
                    assert h > -1e-14 and 1/(2+h) >= .25 and abs(1+h*z+z*z) < 1e-13
                    badnum += 1
                    continue
                for c in C:
                    if all(B*dist(x, z) >= d for z in c):
                        c.extend([x, y])
                        break
                else:
                    C.append([x, y])
            assert len(C) <= 5*M and badnum <= 3*M
            n = 16*B
            for c in C:
                A = np.array([origin]+c)
                Z = A[None, :, :]-A[:, None, :]
                U = np.abs(Z) % d
                V = np.minimum(U, d-U)/d
                K = np.prod((np.sinc(n*V)/np.sinc(V))**2, axis=2)
                t = np.max(np.sum(abs(K-np.eye(len(A))), axis=0))
                assert t < .1
                worst = max(worst, t)
                coeff = np.linalg.solve(K[1:, 1:], -K[1:, 0])
                assert np.linalg.norm(coeff, 1) < 1/9
                assert np.max(abs(coeff[::2]-coeff[1::2])) < 1e-13
                assert np.max(abs(K[1:, 0]+K[1:, 1:]@coeff)) < 1e-13
                cols += 1
            bad += badnum
            tests += 1
    print("Fejer", tests, cols, bad, "max_offdiag", worst)


def resonance():
    # c=r=1, or c the largest 5-power <= r. No scan of all d units needed.
    cnt = 0
    for m in (1, 3, 9, 25, 81, 625, 3125):
        for r in (1, 3, 9, 27, 243, 2187):
            c = 1
            while 5*c <= r:
                c *= 5
            S = 100*m
            d = 15
            while d < 10**4*m*(r*S)**2 or d % (r*m) or d % c:
                d *= 15
            D = d//(c*r)
            I = [i for i in range(S, 2*S+1) if gcd(i, c) == 1 and
                 gcd((c+r*i)*(c+2*r*i), 15) == 1]
            assert len(I) >= S/6
            assert 24*pi*S/1000 - len(I)*log(2) < log(.99)
            assert cos(2*pi*c/(1000*r)) > .99
            # Selected exact lifts and local occupancy, around random centres and the generator.
            for j in range(30):
                t = 1 if j == 0 else rng.randrange(1, d)
                while gcd(t, d) > 1:
                    t += 1
                i = rng.choice(I)
                X, Y = (t % (d//c)), (t*i % (d//r))
                assert (Y-i*X) % D == 0 and gcd(X, D) == 1
                a, b = (t*(c+r*i)) % d, (t*(c+2*r*i)) % d
                assert 3*max(min(a, d-a), min(b, d-b)) >= r*S
                # Along this vertical slice, the i's fitting one y window have bounded multiplicity.
                if t == 1:
                    assert sum(abs(i-k) <= 2*m for k in I) <= 2*m+1 or r > 1
                if m <= 25:
                    hit = []
                    for x in range(X, X+3*m*r//c+1):
                        if gcd(x, D) > 1:
                            continue
                        for k in I:
                            y = Y+(k*x-Y) % D
                            if y <= Y+2*m:
                                hit.append((x,y,k,(y-k*x)//D))
                    assert len(hit) <= 26*m and len({u[2] for u in hit}) == len(hit)
                    if len(hit) >= 3:
                        x, y, k, n = hit[0]
                        z, v, l, h = hit[1]
                        assert all((k-l)*(u[3]-n) == (k-u[2])*(h-n) for u in hit)
            cnt += 1
    print("resonance", cnt)


def rounding():
    # For a single d=3 orbit (1,2) on a 2 x 2 box the lattice is
    # (a,a+b,a+b,b), and w is a strictly positive point in this lattice cone.
    T = np.array([[1,0],[1,1],[1,1],[0,1]], dtype=float)
    y = np.array([1,25,9,225])
    assert np.all((y@T) % 7 == 0)
    U = np.array([(i,j) for i in range(-25,26) for j in range(-25,26)])
    N = 0
    for j in range(1,10):
        v = np.array([j,10-j])/30
        w = T@v
        R = T/w[:,None]
        # Gram of the dual to D^{-1} Lambda.
        M = np.linalg.inv(R.T@R)
        V = U[np.any(U, axis=1)]
        L = np.sqrt(np.sum((V@M)*V, axis=1))
        for H in (.001,.01,.1,.2,1,5,10,14,30,40.03):
            rho = np.min(np.linalg.norm(U@R.T-H, axis=1))
            f = (V@v)*H
            s = np.max(abs(f-np.rint(f))/L)
            assert s <= rho+1e-12 and rho <= 6*s+1e-12
            if H*(w@y) < 3.5:
                t = (y@T)/7
                assert H*(t@v)/np.sqrt(t@M@t) >= H
            N += 1
    print("rounding diagnostics", N)


if __name__ == '__main__':
    fejer()
    resonance()
    rounding()
