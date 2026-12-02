import sys
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path

def orbit(base, m):
    x, out = 1, []
    while not out or x != 1:
        out.append(x)
        x = x*base % m
    return out

def local(m, g, h):
    out = [Counter() for _ in range(m)]
    for i, x in enumerate(orbit(3, m)):
        for j, y in enumerate(orbit(5, m)):
            out[(x+y) % m][i % g, j % h] += 1
    return out

def fibers(m, n):
    assert gcd(m, n) == 1
    a, c = (len(orbit(3, q)) for q in (m, n))
    b, d = (len(orbit(5, q)) for q in (m, n))
    g, h = gcd(a, c), gcd(b, d)
    x, y = local(m, g, h), local(n, g, h)
    counts = [sum(v*u.get(key, 0) for key, v in t.items()) for t in x for u in y]
    A, B = lcm(a, c), lcm(b, d)
    assert sum(counts) == A*B
    return g, h, A, B, max(counts)

assert fibers(8, 13) == (1, 2, 6, 4, 2)
assert fibers(13, 41) == (1, 4, 24, 20, 5)
assert fibers(56, 13) == (3, 2, 6, 12, 2)
assert fibers(728, 11) == (1, 1, 30, 60, 6)
assert max(sum(row.values()) for row in local(13, 1, 1)) == 2

for gamma, K in ((F(2,3), F(8,9)), (F(1,4), F(5,8)),
                 (F(1,5), F(3,5)), (F(1,2), F(3,4))):
    s = 4*(K/gamma-1)
    assert s >= 1 and K >= 9*gamma/8 and K >= F(1,2)+1/(2*s)
    a = K-F(1,2)
    b = 2*a-(1+gamma)
    c = 2-2*gamma
    assert b*b <= 4*a*c or (a*s*s+b*s+c >= 0 and 2*a*s+b >= 0)

theta = 1-F(1,117)-F(19,72*533)
q, eta, n = F(1,5), F(1,10001), 12
mu = F(1,4)+F(3,8)*eta
mE = sum((e+eta*e*e)*q**e for e in range(n))/sum(q**e for e in range(n))
pure = q**n*(F(n*n)/(1-q)+2*n*q/(1-q)**2+q*(1+q)/(1-q)**3)
high = (F(1,4)-eta)*(1-q)*pure
assert (theta, mu, mE, pure, high) == (
    F(38029,38376), F(20005,80008), F(1816976273,7266816609),
    F(1203,1562500000), F(12026391,78132812500000))
assert mu > mE and high > 0
for base in (3, 5):
    k = 16*17**6
    assert pow(base, k, 17**7) == 1
    assert all(pow(base, k//p, 17**7) != 1 for p in (2, 17))
assert 17**7 > 2**26 and lcm(k, 24) > 670681107 and lcm(k, 20) > 457811078
assert len(orbit(5, 533)) == 20 and 5**11 <= 2**26 < 5**12
assert pow(3, 4*5**11, 5**12) == 1
assert all(pow(3, (4*5**11)//p, 5**12) != 1 for p in (2,5))
assert 4*5**11 > 27225

def swap(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b, 1)

def frac(q):
    return f"F({q.numerator},{q.denominator})"

p = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked/replay_L20_projection.py"
data = p.read_bytes()
assert sha256(data).hexdigest() == "e6e265f6559ba52d587e9c56f863085d21f59bac42b7ce026dbdef1081468af4"
src = data.decode()
edits_old = (
    '    ("r(F(3,2)*(M*(1/a+1/b)+F(3,8)*T/b**2))",\n'
    '     "r(F(1)*(M*(1/a+1/b)+F(3,8)*T/b**2))"),'
)
new_edits = (
    ("r(F(3,2)*(M*(1/a+1/b)+F(3,8)*T/b**2))", f"r({frac(theta)}*M*(1/a+1/b))"),
    ("r(F(3,4)*T)/b, T/(2*c*l-1)",
     f"r({frac(mu+high)}*T-{frac(mE)}*(T-M)+{frac(3*pure/4)})/b, T/(2*c*l-1)"),
)
src = swap(src, edits_old, "\n".join(f"    ({a!r},{b!r})," for a,b in new_edits))
src = swap(src, "134675990993925668,134643873271286638",
                "131034756500475013,131002638777835982")
src = swap(src, "    refunds, receipts = [], []", "    refunds, receipts, erased = [], [], []")
src = swap(src, "        counts, both = Counter(), Counter()",
                "        counts, both, erase = Counter(), Counter(), F(0)")
src = swap(src, "                    gamma = GAMMA[m]",
                "                    if m == 8:\n"
                "                        erase += F(c1)/(8*s)\n"
                "                    gamma = GAMMA[m]")
src = swap(src, "        refunds.append(saved)", "        refunds.append(saved)\n        erased.append(erase)")
src = swap(src, "    return refunds", "    return refunds, erased")
src = swap(src, 'R = refund(g["ln"])',
                'R0, erased = refund(g["ln"])\nR = [a-b for a,b in zip(R0,erased)]')
code = '''
delta=F(1,4)
rho=(1-F(1,2**24))/(3-F(1,2**24))
assert 1+g["ln"](F(Z//8))[1]<17
oldWW='f"    WW={cls}(3,2)*({S}-L)+{cls}(8,5)",'
k=F(3,2)*(1-delta*rho)
p=swap(p,oldWW, f'f"    WW={{cls}}({k.numerator},{k.denominator})*{{S}}-{{cls}}(3,2)*L+{{cls}}(149,40)",')
r8=swap(r,"    for j in range(3):","    for j in (2,):")
rank8={"__name__":"audit"}
exec(r8,rank8)
'''
marker = 'rank, env = {"__name__": "audit"}, {"__name__": "audit"}'
src = swap(src, marker, code+marker)
old = '''    rows = rank["profile"](ln)
    assert all(F(3*Z, 4)+t/2 > x for (_, t), x in zip(rows, R))
    return rows'''
new = '''    rows = rank["profile"](ln)
    rows8 = [rank8["ranked_axis"](ln,PANEL,b,a)[0] for b,a in ((3,A0),(5,B0))]
    corrected = [(m-delta*m8,t-delta*t8) for (m,t),(m8,t8) in zip(rows,rows8)]
    assert all(F(3*Z,4)+t/2>x for (_,t),x in zip(corrected,R))
    assert rows8==[(F(2961640741709,10**12),F(746500997479052288,732421875)),
                   (F(2846095449477,10**12),F(874281456269611008,1220703125))]
    assert erased==[F(852951533,24),F(3973558421,160)]
    assert R==[F(420634523659,7680),F(271869433267,6400)]
    return corrected'''
src = swap(src, old, new)
exec(compile(src, "<shared-period whole-window replay>", "exec"), {"__name__": "audit"})
