# Replay in the GRH directory: TMPDIR="$PWD/.work" python3 -I -B -S code/siftlow_psd.py
from fractions import Fraction as F
from math import ceil, floor
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from siftlow import rows, tables, read, P, Z, A0, Q0, D10, V0, Z0

N = 27
full = range(N)


def rank_psd(a):
    # Clear denominators after each Schur complement, using an exact minor.
    a = [z.copy() for z in a]
    rank = 0
    prev = 1
    for i in full:
        d = a[i][i]
        assert d >= 0
        if not d:
            assert all(a[i][k] == 0 for k in range(i+1, N))
            continue
        for k in range(i+1, N):
            for l in range(k, N):
                x = d*a[k][l]-a[i][k]*a[i][l]
                assert x % prev == 0
                a[k][l] = x//prev
        prev = d
        rank += 1
    return rank


def inspect():
    m, j = [rows("siftlow_"+s) for s in ("matrix", "joint")]
    assert [r for r in j if r[0] != "entry" or int(r[2])+int(r[3]) <= 26] == m
    G = {b: [[0]*(N+1) for _ in full] for b in range(8,25)}
    for key,*v in j:
        if key == "entry":
            band,r,s,x = map(int,v)
            assert 0 <= r < N and r <= s <= N and x > 0
            assert not G[band][r][s]
            G[band][r][s] = x
            if s < N:
                G[band][s][r] = x
    for r in rows("sharednorm"):
        if r[:2] == ["cost","10"]:
            assert int(r[3]) == Q0*P
        if r[:2] == ["test","10"]:
            assert int(r[2]) == D10*P
        if r[:3] == ["joint","10","nonzero"]:
            assert int(r[4]) == V0*P and int(r[5]) == Z0*P
            assert F(int(r[7]), P) == A0+F(8844915889698844,P)
    # Match the printed prices, slopes, reserves and mass diagnostics.
    text = Path("SIFTLOW.md").read_text()
    for name,*z in rows("siftlow")[2:]:
        assert (name+"&"+"&".join(z[-5:])) in text
    return G


def test(k, X, Y, G, gamma, th):
    # Synthetic nonnegative coefficients. No SDP-feasibility claim for the data.
    h = 1-th
    x, y = X[k], Y[k]
    c = [sum(g[:k+1]) for g in G]
    area = sum(c[:k+1])
    if not x or area < x:
        return
    t2 = h*h*x/4
    z = h*x/(2*area)
    assert z*z*area <= t2
    b = [F(0) for i in full]
    need = gamma*(h*x+th*(x+y))
    for i in range(k,-1,-1):
        b[i] = min(need, 2*gamma*(z*c[i]+th*G[i][N]))
        need -= b[i]
    if need:
        return
    costs = [0]
    for i in full:
        assert b[i] <= 2*gamma*(z*c[i]+th*G[i][N])
        diff = sum(b[:i+1])-gamma*th*(X[i]+Y[i])
        if max(diff,0)**2 > 4*gamma**2*t2*X[i]:
            return
        costs.append(h*(gamma*h*X[i]-diff))
    primal = gamma*t2+h*(gamma*th*(x+y)-sum(b[:k+1]))/2
    dual = -gamma*t2
    assert primal == dual < 0
    if min(costs) <= dual:
        return
    return sum(b), -dual, min(costs)-dual


def main():
    mats = inspect()
    x, y, _, scale = tables()
    th = read()[1][4096]
    slope = F(next(int(z[6]) for z in rows("siftlow") if z[0]=="D3"), Z)
    total = [F(0)]*3
    count = 0
    for j, G in mats.items():
        rank = rank_psd(G)
        X = [x[j,k]*scale for k in full]
        Y = [y[j,k]*scale for k in full]
        H = [[scale*u for u in row] for row in G]
        order = sorted(full, key=lambda i: (abs(i-max(7,j-7)), i))
        for k in order:
            cert = test(k, X, Y, H, slope, th)
            if not cert:
                continue
            print("band",j,"rank",rank,"test",k,ceil(P*cert[0]),
                  floor(P*cert[1]),floor(P*cert[2]))
            if j <= 21:
                count += 1
                total = [a+b for a,b in zip(total,cert)]
            break
        else:
            print("band",j,"rank",rank,"no-test")
    print("tested_D3",count,ceil(total[0]*P),floor(total[1]*P),floor(total[2]*P))


if __name__ == "__main__":
    main()
