# Replay: python3 -I -B -S code/rayflex.py | cmp - code/receipts/rayflex.txt
"""Small rational regression tests for RAYFLEX. No logarithm quadrature."""
from fractions import Fraction as F
from math import comb, gcd
from decimal import Decimal as D, localcontext


def analytic():
    with localcontext() as c:
        c.prec = 75
        z = D(40).exp()
        t = D(2)*z.sqrt()
        assert t*t.ln() < z/10000
        assert D(2**32).ln()+40 < z/100
        assert D(2**25).ln()+80 < D('.0097')*z
        assert D(2**26).ln()+40 < (D('.999')-D('.66')-1/D(3))*z
        assert D(2**14).ln() < (D('.34')-D('.0005')-1/D(3))*z
        assert (D(2**27).ln()+40 < (D('.34')-1/D(3))*z)
        assert D(4).ln()*32-3 > 41
        assert D(4).ln()/5 > D(1)/8
        assert D(2).exp() < 8 and 2**11*2**4 == 2**15
    print("exponent and constant margins: PASS")


def poly():
    # Coefficients of shifted Legendre polynomials from the defining derivative.
    polys = []
    checks = 0
    for n in range(27):
        a = [(-1)**(n-i)*comb(n,i)*comb(n+i,i) for i in range(n+1)]
        assert sum(a) == 1 and a[0] == (-1)**n
        for i,u in enumerate(a):
            v = a[i+1] if i < n else 0
            assert (i+1)**2*v == (i*(i+1)-n*(n+1))*u
            if i < n:
                assert (i+1)*v == sum((2*j+1)*(1-(-1)**(n+j))*polys[j][i]
                                      for j in range(i,n))
        polys.append(a)
        for j,b in enumerate(polys):
            assert sum(F(u*v, i+k+1) for i,u in enumerate(a) for k,v in enumerate(b)) == F(j==n,2*n+1)
            checks += 1
    print("Legendre degrees 0..26, inner products", checks, "PASS")


def orbit7(p):
    r, s = (pow(a,(p-1)//7,p) for a in (3,5))
    if r == 1:
        return -1 if s == 1 else 7
    return next(i for i in range(7) if pow(r,i,p) == s)


def solve(mat, vec):
    n = len(vec)
    rows = [list(a)+[b] for a,b in zip(mat,vec)]
    for i in range(n):
        d = rows[i][i]
        assert d > 0
        r = rows[i] = [v/d for v in rows[i]]
        for j in range(n):
            if j == i:
                continue
            w = rows[j][i]
            rows[j] = [v-w*u for u,v in zip(r,rows[j])]
    return [r[-1] for r in rows]


def basis(x, h):
    return [x**i for i in range(h)]


def correction(points, target):
    h = len(target)
    n = len(points)
    sums = [sum(x**i for x in points) / F(n) for i in range(2*h-1)]
    mat = [sums[i:i+h] for i in range(h)]
    coeff = solve(mat,[u-v for u,v in zip(target,sums)])
    return [(F(1)+sum(c*x**i for i,c in enumerate(coeff)))/n for x in points]


def sample(X=5_000_000, h=4, eta=20):
    mark = bytearray(b'\x01')*(2*X+1)
    for j in range(2,1+int((2*X)**.5)):
        if mark[j]:
            mark[j*j::j] = bytes((2*X-j*j)//j+1)
    cells = {b:{j:[] for j in range(-1,8)} for b in range(15) if gcd(b,15)==1}
    for p in range(X+(15-X)%28,2*X+1,28):
        if mark[p]:
            cells[p%15][orbit7(p)].append(p)
    print("inert prime positions, 7 divides M",sum(len(ps) for dd in cells.values() for ps in dd.values()))
    tests = 0
    worst = F()
    count = 0
    total = F()
    splits = {}
    for b,dd in cells.items():
        # Use two distinct nonzero orbits and force a single position.
        a,c = sorted(range(8),key=lambda j:(-len(dd[j]),j))[:2]
        src,dst = dd[a],dd[c]
        p0 = src[len(src)//2]
        def xf(p):
            return F(p-X,X)
        u = [F(1,j+1) for j in range(h)]
        v = [y+z/eta for y,z in zip(u,basis(xf(p0),h))]
        flow = {p0:F(1)}
        for ps,sign,g in [(src,1,u),(dst,-1,v)]:
            pts = [p for p in ps if p != p0]
            count += len(pts)
            w = correction([xf(p) for p in pts],g)
            for p,d in zip(pts,w):
                assert 0 < eta*d < 1 and p not in flow
                flow[p] = sign*eta*d
                total += eta*d
                worst = max(worst,eta*d)
        for p,t in flow.items():
            assert orbit7(p) == (a if t > 0 else c) and p%15 == b
            splits[p] = (a,c,t)
        for i in range(h):
            assert sum(t*xf(p)**i for p,t in flow.items()) == 0
        print("unit",b,"orbits",a,c,"counts",len(src),len(dst),"forced",p0)
    assert total == len(cells)*(2*eta+1)
    for m in (1,3,5,15):
        tab = {}
        for p,(a,c,t) in splits.items():
            for j,sg in ((a,-1),(c,1)):
                for i,x in enumerate(basis(xf(p),h)):
                    key = (p%m,j,i)
                    tab[key] = tab.get(key,F()) + sg*t*x
        assert not any(tab.values())
        tests += len(tab)
    print("other positions",count,"mass transferred there",total,
          "max in millionths, rounded up", -((-worst*10**6)//1))
    print("distinct cell-orbit-degree checks, moduli 1,3,5,15:",tests,"PASS")


if __name__ == '__main__':
    analytic()
    poly()
    sample()
