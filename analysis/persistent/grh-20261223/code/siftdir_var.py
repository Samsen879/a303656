# Replay from here: TMPDIR="$PWD/.work" python3 -I -B -S code/siftdir_var.py
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys
from functools import cache
sys.path.insert(0, str(Path(__file__).resolve().parent))
from siftdir import N, R, S, up, printed, groups, primes, tick, grid

EXTRA = {33:3, 35:5, 37:7, 39:9}
EPS = {256: 35, 1024: 139, 4096: 553, 16384: 2211}
P, M = F('2.001'), 1 << 40


def eighth(x):
    # ceil of S times x^(1/8), x positive
    z = (x.numerator*S**8-1)//x.denominator
    return isqrt(isqrt(isqrt(z)))+1


@cache
def binary_powers(d):
    scale = 1 << 160
    a = 2*scale**d
    l, r = scale, 2*scale
    while r-l > 1:
        m = (l+r)//2
        if m**d < a:
            l = m
        else:
            r = m
    assert (r-1)**d < a <= r**d
    z = [scale]
    for j in range(1, d):
        z.append(up(z[-1]*r, scale))
    return z


def p2(n, d):
    r, t = divmod(n, d)
    return up(S*binary_powers(d)[t], 1 << (160-r))


def low_d():
    # Exact lengths capped at N, positive-power update.
    w = {1: [S]+[0]*N}
    for p in primes(241):
        b = tick(p)
        nw = {}
        for g, x in w.items():
            y = [0]*b
            for l in range(N-b):
                y.append(up(x[l]+y[l], p))
            y.append(up(sum(x[N-b:])+sum(y[N-b:]), p-1))
            z = [up(4*a, 3) if p <= 31 else 2*a for a in y]
            if R%p == 0:
                nw[g] = x
                nw[g*p] = z
            else:
                nw[g] = [u+v for u, v in zip(x, z)]
        w = nw
    return w


def low_f(omit=''):
    src = Path('code/receipts/siftdir_hist'+omit+'.csv')
    a = {}
    for line in src.read_text().splitlines():
        g, t, *v = map(int, line.split(','))
        assert len(v) == N+1 and v == sorted(v, reverse=True)
        row = a.setdefault(g, {})
        assert t not in row
        row[t] = [x << 40 for x in v]
    assert all(set(x) == {0, 1, 2, 3, 4, 8, *EPS, *(-k for k in EPS), *EXTRA, *(-k for k in EXTRA)} for x in a.values())
    return a


def high_d(x, b, s):
    y = x[:b]
    for i in range(b, N):
        y.append(x[i]+up(s*y[i-b], S))
    y.append(up(S*x[N]+s*sum(y[N-b:]), S-s))
    return y


def high_f(x, b, s):
    y = [up(S*x[0], S-s)]
    for i in range(1, N-b+1):
        y.append(x[i]+up(s*y[max(0, i-b)], S))
    return y


def high(x, b, u):
    for t, s in u.items():
        x[t] = high_f(x[t], b, s)
    for k in (*EPS, *EXTRA):
        n = EXTRA[k] if k in EXTRA else isqrt(k)
        for t, alpha, j in [(k, n, 4), (-k, n*n, 8)]:
            a = alpha*u[j]
            y = x[j]
            x[t] = [x[t][i]+up(a*y[max(0, i-b)], S) for i in range(len(y))]


def blend(k, q, r):
    assert q <= k
    z = eighth(F(k, q)**(4*r))
    n = [1, 3, 5, 7, 9]
    for l, h in zip(n, n[1:]):
        if l**r*S <= z <= h**r*S:
            tag = lambda t: 4*r if t == 1 else (30+t)*(1 if r == 1 else -1)
            a = h**r*S-z
            b = z-l**r*S
            u, v, den = a, b, a+b
            return lambda x, i: up(u*x[tag(l)][i]+v*x[tag(h)][i], den)
    assert False


def exclude(z, r):
    if not r:
        return 0
    if r >= z:
        return z
    return min(z, 2*(isqrt(z*r-1)+1)-r)


def price():
    assert all(p**65 >= 1 << (6*tick(p)) for p in primes(241))
    w, z, grp = low_d(), low_f(), groups()
    nz = low_f('3')
    assert set(w) == set(z) == set(nz)
    print("classes", len(z), "groups", len(grp), "primes", sum(a[0] for a in grp.values()))
    # W, outer q and each f endpoint use grid S. Pair variance uses S^4.
    coeff, total = {}, {k: 0 for k in EPS}
    full = {k: 0 for k in EPS}
    broad = {k: 0 for k in EPS}
    raw = 0
    prior = {k: 0 for k in EPS}
    dhi = [p2(40*j, 427) for j in range(N)]
    for k, eps in EPS.items():
        assert k*k*P/M <= F(eps, 10**5)**2
        assert isqrt(k)**2 == k
        c = [[p2((k.bit_length()-2)*(4-t)*65-6*j*(4-t), 520)
              for j in range(N+1)] for t in range(4)]
        v = [up(2001*k*k*S*d, 1000*M) for d in dhi]
        coeff[k] = (c, v)
    gr = grid(grp)
    mixed = [0, 0]
    eps_scale = eighth((P/M)**4)*S
    gain = [p2(-3*j, 65) for j in range(N+1)]
    for b, (count, s, wq, q) in grp.items():
        assert tick(q) == b and count > 0 and s < S
        u = {t: up(s*eighth(F(1, q**t)), S) for t in (0, 1, 2, 3, 4, 8)}
        assert u[0] == s
        small = gr[b][1]
        scale = eighth((P/q)**4)
        for g in w:
            w[g] = high_d(w[g], b, s)
            high(z[g], b, u)
            high(nz[g], b, u)
            cross = 0
            for j, d in enumerate(w[g]):
                i = max(0, N-b-j)
                A = small[g][i]
                B = min(gain[j]*scale*z[g][4][i], eps_scale*z[g][0][i])
                A0 = min(A, nz[g][0][i]) if g%3 == 0 else 0
                B0 = min(B, gain[j]*scale*nz[g][4][i], eps_scale*nz[g][0][i])
                cross += d*(A*B-(A-A0)*(B-B0))
            mixed[0] += 2*wq*cross
            if g%3:
                mixed[1] += 2*wq*cross
            raw += wq*sum(t*z[g][0][max(0, N-b-j)]**2 for j, t in enumerate(w[g]))
        for k, eps in EPS.items():
            mu = F(50000+eps, 10**5)
            a = eighth((P*k/q)**4)
            b0 = eighth((mu/q)**4)
            c, v = coeff[k]
            cs = [eighth((P*k*k/q)**t) for t in range(4)]
            price = flexible = 0
            if q <= k:
                r1, r2 = blend(k, q, 1), blend(k, q, 2)
                a1, b1 = eighth((P*k)**4), eighth(mu**4)
            root = isqrt(k)
            for j in range(N+1):
                i = max(0, N-b-j)
                c0, c1, c2, c3 = (up(c[t][j]*cs[t], S) for t in range(4))
                def bounds(r):
                    x = r[0][i]
                    low = min(c0*x, c1*r[1][i], c2*r[2][i], c3*r[3][i])
                    y = root*r[4][i]
                    e = min(a*y, b0*y+low)
                    p0 = min(e*e, x*(b0*b0*k*r[8][i]+c0*c0*x))
                    if j < N:
                        p0 = min(p0, v[j]*x*x)
                    y = r[k][i]
                    e = min(a*y, b0*y+low)
                    t = min(p0, e*e, x*(b0*b0*r[-k][i]+c0*c0*x))
                    if q <= k:
                        y = r1(r, i)
                        e = min(a1*y, b1*y+low)
                        p0 = min(p0, e*e, x*(b1*b1*r2(r, i)+c0*c0*x))
                    return min(t, p0), p0
                for g, r in z.items():
                    d = w[g][j]
                    if not d:
                        continue
                    z1, z2 = bounds(r)
                    u1, u2 = bounds(nz[g])
                    price += d*exclude(z1, u1)
                    flexible += d*exclude(z2, u2)
                    prior[k] += wq*d*z2
            total[k] += wq*price
            full[k] += wq*(price if q > k else flexible)
            broad[k] += wq*flexible
        if b in [105, 128, 160, 192, 224, max(grp)]:
            print("through", b, "raw", printed(F(raw, S**4)),
                  "V", *(printed(F(total[k], S**6)) for k in EPS), flush=True)
    print("mixed_per_K", *(printed(F(m, S**6)) for m in mixed))
    for k in EPS:
        print("upper", k, EPS[k], *(printed(F(x[k], S**6)) for x in (total, full, broad, prior)))
    return {k: F(total[k], S**6) for k in EPS}


if __name__ == '__main__':
    price()
