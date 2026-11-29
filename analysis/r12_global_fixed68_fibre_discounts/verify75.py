from collections import Counter
from fractions import Fraction as F
from itertools import product

from lift75 import G, PH0, W, S, KEYS, NATIVE, ledgers, q5, score, at, exact_readers
from guarded74 import legal
from residual74 import literal

MENU = {34: ((0,3,7),(0,1,3)), 109: ((2,5,7),), 130: ((5,7,8),)}
SIX = (13,42,48,70,148,154)

def sign_control():
    assert pow(9,5,25) == 24 and pow(9,203,841) == 840
    assert pow(5,18,25) == 0 and pow(5,18*203,841) == 1
    X = [pow(81,x,841) for x in range(203)]
    Y = [pow(5,18*y,841) for y in range(203)]
    assert len(set(X)) == len(set(Y)) == 203
    U = [3*pow(81,r,25) % 25 for r in range(5)]
    assert len(set(U)) == 5 and not set(U) & {(-u) % 25 for u in U}
    H = [Counter((eps*3*u+v) % 841 for u,v in product(X,Y)) for eps in (1,-1)]
    assert tuple(max(h.values()) for h in H) == (87,87)
    f, rho = q5(10,0)
    assert f == (3000,2375,2375,2375,3000)
    assert rho[1,1] == F(21,25) and rho[5,1] == F(24,25)
    assert U[0] == 3 and H[1][4] == 87 and f[0] == max(f)
    assert F(H[1][4]*f[0], 3125*5*203**2) == F(87,5*203**2)*rho[5,1]

def states():
    coarse = G.states(PH0)
    out = {}
    for i, j in product(range(11), range(151)):
        f, rho = q5(i, j)
        key = f, tuple(rho[K] for K in KEYS)
        out.setdefault(key, (coarse[f][0], []))[1].append((i,j))
    assert len(out) == 313 and sum(len(L) for _,L in out.values()) == 11*151
    return out

def main():
    assert len(S) == 68 and S == G.S | {223} and W.SIX <= S <= W.columns().keys()
    for n, V in MENU.items():
        assert all(set(D) <= set(legal(PH0,n))-{4} for D in V)
    sign_control()
    exact_readers()
    F0 = ledgers(tuple(D for V in MENU.values() for D in V))
    old = {34:-2131906219, 109:-2695068689, 130:-3409035437}
    for n, V in MENU.items():
        D = V[0]
        r, u, v, _ = NATIVE[n]
        assert literal(F0[D][:8], D, (r,), (u,v)) == (old[n],)
        print("native", n, old[n], at(F0[D],D,n), at(F0[D],D,n,n==130))

    profiles = states()
    for n, V in MENU.items():
        bags = [(D, score(F0[D]), G.profiles(PH0,D)) for D in V]
        bad = []
        best = None
        rows = 0
        for (f,ratios), (loss,ijs) in profiles.items():
            rho = dict(zip(KEYS,ratios))
            for t in range(163):
                vals = []
                for D, margin, (den,cols) in bags:
                    delta, H = cols[t]
                    cap = F(max(G.dot(g,f) for g in H), den*3125)
                    vals.append((margin(loss,delta,cap,rho),D))
                m, D = max(vals)
                if m <= 0:
                    assert n == 130 and ijs == [(10,0)] and t in SIX
                    assert len(bags) == 1 and bags[0][0] == D
                    bad.append((t,m))
                    m = margin(loss,delta,cap,rho,True)
                assert m > 0
                item = m, ijs[0], t, D
                best = item if best is None else min(best,item)
                rows += 1
        assert rows == 313*163
        assert tuple(sorted(t for t,_ in bad)) == (SIX if n == 130 else ())
        assert best[0] == {34:758629527,109:186136245,130:159624310}[n]
        print("whole state", n, rows, best, "repairs", sorted(bad))
    print("PASS: all three branches; inherited total 4788/4788")

if __name__ == "__main__":
    main()
