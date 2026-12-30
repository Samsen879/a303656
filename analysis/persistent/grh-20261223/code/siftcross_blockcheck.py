# Replay: TMPDIR="$PWD/.work" python3 -I -B -S code/siftcross_blockcheck.py
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from siftcost_audit import small
from siftdir import S, groups, primes, up, printed

N = 427
CAP = 342
assert S == 1 << 90


def inputs():
    x = {k: v[:CAP]+[sum(v[CAP:])] for k, v in small(True).items()}
    y = {}
    for row in Path('code/receipts/siftdir.csv').read_text().splitlines():
        a, g, *vals = map(int, row.split(','))
        if a and g % 3 == 0:
            y[g] = [z << 40 for z in vals]
    assert y.keys() == x.keys() and len(x) == 16
    ps = [p for p in primes((1 << 24)-1) if p > 241]
    m, grid = 0, []
    for b, (cnt, s, w, p0) in groups().items():
        a = same = full = 0
        norm = S
        assert ps[m] == p0
        for p in ps[m:m+cnt]:
            u = up(S, p*p)
            same += u*a
            full += u*(a+up(S, p))
            a += up(2*S, p)
            norm += up(2*norm, p-1)
        assert a == s
        m += cnt
        v = F(s, S)
        coefs = []
        for diff in (False, True):
            # Exact positive coefficients, before scaling to the upper grid.
            def mass(j):
                return (2**j-1 if diff else 1)*v**j/(1 if j == 1 else 2)

            def tail(j):
                d = (2*v)**j/(1-2*v)-v**j/(1-v) if diff else v**j/(1-v)
                return d/2+(mass(1)/2 if j == 1 else 0)

            terms = []
            for j in range(1, 6):
                assert mass(j)+tail(j+1) == tail(j)
                terms.append((ceil(mass(j)*S), ceil(tail(j)*S)))
            coefs.append(terms)
        grid.append((b, p0, w, up(same, s), up(full, s), norm, *coefs))
    assert m == 1077818 and len(grid) == 172
    return x, y, grid


def append_mass(x, b, terms):
    # One-, two-, three- and four-letter classes. Tails end at CAP.
    z = [0]*(CAP+1)
    for j, (v, t) in enumerate(terms, 1):
        d = j*b
        if d >= CAP+b:
            break
        for h in range(max(0, CAP-d)):
            z[h+d] += v*x[h]
        z[CAP] += t*sum(x[max(0, CAP-d):CAP-d+b if j > 1 else CAP+1])
    return [(a+S-1)//S for a in z]


def shift(x, b, terms, n):
    a = x[0]
    out = [a+(a*terms[0][1]+S-1)//S]
    for j, (_, tail) in enumerate(terms):
        if j*b >= n:
            break
        end = min(n, (j+1)*b)
        common = tail*a
        if j == 0:
            c = (common+S-1)//S
            out.extend(v+c for v in x[1:end+1])
        elif j == 1:
            u = terms[0][0]
            out.extend(x[i]+(common+u*x[i-b]+S-1)//S for i in range(b+1, end+1))
        else:
            for i in range(j*b+1, end+1):
                c = common+sum(terms[k-1][0]*x[i-k*b] for k in range(1, j+1))
                out.append(x[i]+up(c, S))
    assert len(out) == n+1
    return out


def cost(h, y, cap, b):
    # h has support >= b. Pair all excess mass with y[0].
    val = 0
    for k, (v, total) in h.items():
        a = y[k]
        c = 0
        for x, z in zip(v, a[cap:0:-1]):
            val += x*z*z
            c += x
        val += (total-c)*a[0]**2
    return val


def repeated(x, b, q, n):
    y = [up(q*x[0], q-1)]
    for i in range(1, n+1):
        y.append(x[i]+up(y[max(0, i-b)], q))
    return y


def run(level, x, base, grid):
    x, base = dict(x), dict(base)
    allq = inner = 0
    norm = S
    for i, (b, _, _, _, _, z, priv, gap) in enumerate(grid):
        h = {}
        for g, w in x.items():
            update = append_mass(w, b, priv)
            if b > level:
                part = append_mass(w, b, gap)
                h[g] = part[b:], sum(part)
                x[g] = [a+c+d for a, c, d in zip(w, update, part)]
            else:
                x[g] = [a+c for a, c in zip(w, update)]
                base[g] = shift(base[g], b, priv, CAP)
        if b <= level:
            continue
        norm = up(norm*z, S)
        y = base
        for j in range(i, len(grid)):
            r, q, w, s, f, _, terms, _ = grid[j]
            cap = max(0, N-b-r)
            a = cost(h, y, cap, b)
            if i == j:
                t = {k: repeated(v, r, q, cap) for k, v in y.items()}
                allq += norm*s*cost(h, t, cap, b)
                if r < 235:
                    inner += norm*s*a
            else:
                y = {k: shift(v, r, terms, cap) for k, v in y.items()}
                increment = cost(h, y, cap, b)-a
                assert increment >= 0
                allq += norm*(a*w+increment*f)
                if r < 235:
                    inner += norm*(a*w+increment*s)
    return F(allq, S**5), F(inner, S**5)


def main():
    inputs0 = inputs()
    print('grid', S.bit_length()-1, len(inputs0[2]), flush=True)
    for row in Path('code/receipts/siftcross_block.txt').read_text().splitlines()[1:]:
        _, b, x, y, _, _ = row.split()
        p, q = run(int(b), *inputs0)
        assert p <= F(int(x), 1 << 214) and q <= F(int(y), 1 << 214)
        print('block', b, printed(p), printed(q), flush=True)


if __name__ == '__main__':
    main()
