from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent


def verify_pins():
    inputs = loads((HERE / "source-map.json").read_text())["sources"]
    for row in inputs:
        data = (HERE / row["local_path"]).read_bytes()
        assert sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == row["git_blob"], row
    manifest = HERE / "manifest.json"
    if manifest.exists():
        for entry in loads(manifest.read_text())["files"]:
            data = (HERE / entry["path"]).read_bytes()
            assert len(data) == entry["bytes"]
            assert sha256(data).hexdigest() == entry["sha256"], entry
    print("frozen Git blobs", len(inputs))


def extremum_test(U, m, J, k, trials):
    c = (U-m)/(U*J-1)
    pi = (U-m)/(U-c)
    assert 0 < c < m < U and 0 < pi < 1
    assert pi*c+(1-pi)*U == m
    assert pi/c+(1-pi)/U == J

    # Interpolate an affine combination of 1, s, and 1/s.
    # Enforce tangency at c and contact at U.
    B = k/((U+k)*(k+c)**2)
    a1, a0, aminus = -B, B*(U+2*c+k), B*U*c*c/k
    assert aminus > 0
    g = lambda s: 1/(s+k)
    majorant = lambda s: a0+a1*s+aminus/s
    assert majorant(c) == g(c) and majorant(U) == g(U)
    assert a1-aminus/c**2 == -1/(c+k)**2
    for s in trials:
        assert 0 < s <= U
        assert (majorant(s)-g(s))*s*(s+k) == B*(U-s)*(s-c)**2 >= 0
    extremum = pi*g(c)+(1-pi)*g(U)
    assert extremum == a0+a1*m+aminus*J
    jensen = J/(1+k*J)
    assert jensen-extremum == k*(m*J-1)/((1+k*J)*(c+k)*(U+k))
    return jensen-extremum


def is_prime(p):
    return p > 1 and all(p % t for t in range(2, isqrt(p)+1))


def original_winners(P):
    # One fixed physical five-coordinate target across all 216 slices.
    modulus = prod(P)
    phases = list(product(range(2), range(18)))
    survivors = {}
    for c,d in phases:
        xs = [pow(3,c+2*u,modulus) for u in range(315)]
        ys = [pow(5,d+18*v,modulus) for v in range(5)]
        survivors[c,d] = sum(gcd(x+y-3,modulus)==1 for x,y in product(xs,ys))
    winners = []
    for r in range(216):
        eligible = [(c,d) for c,d in phases
                    if (r-3**c-5**d)%8 in (0,1,2,4,5)
                    and ((r-5**d)%3 or (r-5**d)%27 in (9,18))]
        phase = min(eligible, key=lambda phase: (-survivors[phase],phase))
        winners.append((phase,survivors[phase]))
    assert winners[11] == ((0,5),1341)
    assert all(k >= 1095 for _,k in winners)
    print("single physical target control, r=11", winners[11])
    return winners


def numerical():
    P = (7,19,31,11,71)
    delta = prod(F(p-1,p) for p in P)
    assert delta == F(2268000,3220063)
    inert = [p for p in range(7,35802,4) if is_prime(p)]
    W = F(7,4)
    support = prod(F(p,p-1) for p in inert if p not in P)
    assert len(inert) == 1913 and support < W
    print("support product", len(inert), f"{float(support):.15f}", "< 7/4")

    q = (7,6,5,4,3)
    new_rows = (43,127,211,631,883)
    old_row_factors = prod(1+F(p-a,p*p*(a-1)) for p,a in zip(new_rows,q))
    assert old_row_factors == F(415071128604735251419050,412182348413972756153689)
    L2 = prod(1+F(p-a,p*p*(a-1)) for p,a in zip(new_rows[:2],q[:2]))
    assert old_row_factors/L2 == F(13852241092240425,13821177237631009)
    K = F(15007470831624601,14371504259765625)
    K5 = K/old_row_factors
    assert K5 > 1
    C,D,E = (F(n,10**24) for n in
             (271772074279126736580,759407019371064967,291803558458345998))
    # 1/A=1-E, beta/A=C-D.
    inv_A = 1-E
    k = C-D
    lo,hi = F(1095,1575)/delta,1/delta
    c_max = hi*(W-1)/(W*K5-1)
    U_max = W*hi
    refund = inv_A*k*k*(K5-1)/((1+k*K5/lo)*(c_max+k)*(U_max+k))
    claim = F(83,10**11)
    assert refund > claim
    for n in range(1095,1576):
        m = F(n,1575)/delta
        U = W*m
        for variance_ratio in (F(0),F(1,10000),F(1,10),F(3)):
            J = K5*(1+variance_ratio)/m
            diff = extremum_test(U,m,J,k,(U/5, m, U))
            assert inv_A*k*diff >= refund
    # Frozen original ballot. Also check the non-saturated inverse inequality.
    P_star = [(F(2,5),F(1,4)),(F(1),F(1,2)),(F(3,2),F(1,4))]
    m = sum(s*p for s,p in P_star)
    J = sum(p/s for s,p in P_star) + F(1,7)
    diff = extremum_test(F(7,4),m,J,F(1,3),tuple(s for s,_ in P_star))
    assert sum(p/(s+F(1,3)) for s,p in P_star) <= J/(1+J/3)-diff

    winners = original_winners(P)
    for n in set(k_seed for _,k_seed in winners):
        m = F(n,1575)/delta
        diff = extremum_test(W*m,m,K5/m,k,(m,))
        assert inv_A*k*diff > claim

    log = (HERE / "sources/367/root.log").read_text().splitlines()
    upper = next(row.split() for row in log if row.startswith("2 "))
    assert upper[:3] == ["2","224885250841757","227577731963248"]
    n_global, n_slice = [int(v) for v in upper[1:3]]
    scale = 10**18
    assert claim*scale == 830000000
    result = [F(n,scale)-claim for n in (n_global,n_slice)]
    assert result == [F(224884420841757,scale), F(227576901963248,scale)]
    print("K5", K5, "strict refund lower bound in ppm", f"{float(refund*10**6):.15f}")
    print("strict probability ceilings, denominator 1e18", *(int(v*scale) for v in result))


if __name__ == "__main__":
    verify_pins()
    numerical()
