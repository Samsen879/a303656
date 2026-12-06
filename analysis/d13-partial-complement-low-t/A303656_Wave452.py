#!/usr/bin/env python3
"""Exact phase, stock and signed endpoints outside the high-t and H charts."""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

CAPS = "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
COMPOSITION = "9c4a3b70a72ae77666c3de3b0f5779b3b3a9659edc67f1fc170e53d21350089b"
COMPLEMENT = "c686c22548706a5d53181d3f872c4e4558633696e5c46bac7bc1a76e72b8d88d"
AXES = "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"
BRIDGE = "a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6"
M = 22610
G = 3**M
BASE = 3**92378
A, S = (BASE-G)//2, (BASE+G)//2
N0 = S//G


def pin(raw, digest):
    assert sha256(raw).hexdigest() == digest
    return raw


def exact(n, d):
    q, r = divmod(n, d)
    assert r == 0
    return q


def ceil(n, d):
    return -(-n//d)


def v3(n):
    assert n
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def quotient_side(t, r):
    x = t*t - 13*S
    if x < 0:
        return -1
    return (x*x > r*t*t) - (x*x < r*t*t)


def root_end(r):
    assert r >= 0
    # Two downward radicals place this integer less than one below
    # the positive solution of t - 13*S/t = sqrt(r).
    t = (isqrt(r) + isqrt(r+52*S))//2
    if quotient_side(t+1, r) <= 0:
        t += 1
    assert quotient_side(t, r) <= 0 < quotient_side(t+1, r)
    return t, t + (quotient_side(t, r) != 0)


def signed_cut(lo, hi, sigma):
    assert lo <= hi < 0
    return root_end(sigma-lo*lo)[1], root_end(sigma-hi*hi)[0]


def cell_cut(t0, t1, tau, j_stock, h_stock, n):
    scale = 3**tau*exact(h_stock, j_stock)
    lo, hi = max(1, ceil(t0, scale)), min(n, t1//scale)
    # lo > hi denotes an empty positive quotient interval.
    return lo, hi


def first_true(lo, hi, pred):
    assert not pred(lo) and pred(hi)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if pred(mid):
            hi = mid
        else:
            lo = mid
    return hi


def height_outer(t0, t1, j_stock, h_stock, n):
    c = exact(h_stock, j_stock)
    left = 0 if c*n >= t0 else first_true(0, M, lambda x: 3**x*c*n >= t0)
    right = M if G*c <= t1 else first_true(0, M, lambda x: 3**x*c > t1)-1
    return left, right


def ternary_roots(value, depth):
    roots, stride = [0], 1
    for _ in range(depth):
        roots = [a+i*stride for a in roots for i in range(3)
                 if ((a+i*stride)**2-value) % (3*stride) == 0]
        stride *= 3
    return roots, stride


def archives(raw, source):
    stock, _, original_bridge, _ = source["archive"](raw)
    f = [p**e for p, e in stock]
    for _ in range(10):
        with ZipFile(BytesIO(raw)) as z:
            name, = (x for x in z.namelist() if x.endswith(".zip"))
            raw = z.read(name)
    with ZipFile(BytesIO(raw)) as z:
        raw = pin(z.read("D13_fixed_U_shallow_top_complement.zip"), COMPLEMENT)
    with ZipFile(BytesIO(raw)) as z:
        axes = loads(pin(z.read("axes.json"), AXES))
        bridge = loads(pin(z.read("bridge_case.json"), BRIDGE))
    assert bridge == original_bridge
    return f, axes, tuple(int(v, 16) for v in bridge["bridge"])


def rebuild(axis, phi3, hx, h_stock, n, f):
    a = int(axis["a_hex"], 16)
    d = axis["q"]*3**axis["ell"]*prod(phi3(i) for i in axis["J"])
    b, t = exact(A, a), exact(S, d)
    L, Q, T = b-13*a, b+13*a, t-13*d
    assert T > 0 and L < 0 < Q
    x, y = exact(3*L+2*T, 26), exact(3*T-2*L, 26)
    U = BASE+2*(x*x+y*y)
    assert hx(U) == axis["expected_U_hex_sha256"]
    sigma = 26*(U-BASE)
    assert L*L+T*T == sigma and Q*Q-L*L == 52*A
    assert sigma % 3 == 1
    tag, tau = U % 2**32, v3(t)
    j_stock = gcd(d, h_stock)
    e = exact(d, 3**(M-tau)*j_stock)
    k = exact(t, 3**tau*exact(h_stock, j_stock))
    assert j_stock == f[34] and e*k == n
    assert v3(T) == min(tau,M-tau) and v3(L) == 0
    assert signed_cut(L, L, sigma) == (t,t)
    assert cell_cut(t,t,tau,j_stock,h_stock,n) == (k,k)
    broad = root_end(0)[0]+1, root_end(sigma)[1]-1
    assert broad[0] <= t <= broad[1]
    assert k % 96 in (1,17) and e % 96 == 18-k % 96
    print("square anchor",tag,"v3(a),v3(t),v3(T),v3(L)",
          v3(a),tau,v3(T),v3(L),"J=f34; e,k tags",e%96,k%96,
          "f28 owner","e" if e % f[28] == 0 else "k" if k % f[28] == 0 else "split")
    return tag, sigma, L, t, tau, j_stock, k


def check_zero_tau(t0, t1, sigma, H, N, f28):
    low, high = cell_cut(t0,t1,0,1,H,N)
    assert (low,high) == (
        234051456706615291639578074004352521644545954588664249134953,
        239085051015062348732344062528743825803410634621219113116878,
    )
    roots, power = ternary_roots(sigma-3**18, 19)
    assert sorted(roots) == [566299870,595961597]
    assert gcd(H,power*32) == 1
    print("low trace roots mod 3^19",sorted(roots))
    modulus = 32*power
    addresses = {}
    for c in roots:
        z = c*pow(H,-1,power)%power
        tag = 1 if z%3 == 1 else 17
        residue = z+power*((tag-z)*pow(power,-1,32)%32)
        assert residue%96 == tag
        assert (sigma-(H*residue)**2)%power == 3**18
        first = low+(residue-low)%modulus
        count = (high-first)//modulus+1
        assert low <= first <= high and count > 0
        assert H*first >= t0 and H*first <= t1 and N%first != 0
        # Check low and high projections at literally the same address.
        old = (sigma-(13*H*residue)**2)%power
        assert old == 1134077304 and old != 3**18
        addresses[tag] = (residue,count,first,old)
    assert {tag: row[:2] for tag,row in addresses.items()} == {
        1: (3909316993,135339445215360077104696048042714862682891689652),
        17: (21660435281,135339445215360077104696048042714862682891689652),
    }
    assert high < f28
    for tag, (r,n,k,old) in sorted(addresses.items()):
        print("low-t projected tag,residue,count,first,wrong high radicand",tag,r,n,k,old)
    print("low cell k cut",low,high)


def main():
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("composition", type=Path)
    ap.add_argument("caps", type=Path)
    args = ap.parse_args()
    pin(args.composition.read_bytes(), COMPOSITION)
    source = run_path(str(args.composition))
    f, axes, (L0,L1) = archives(pin(args.caps.read_bytes(),CAPS), source)
    H = f[34]*f[36]
    N = exact(N0,H)
    assert prod(f) == N0 and gcd(H,N) == gcd(f[34],f[36]) == 1
    assert v3(A) == v3(S) == M and N0%96 == 17 and H%96 == 1
    data = [rebuild(axis,source["phi3"],source["hx"],H,N,f) for axis in axes[:2]]
    assert [(row[0],row[4]) for row in data] == [(1694572635,3124),(337744603,1431)]
    _, sigma, L, t, tau, J, k = data[0]
    t0,t1 = signed_cut(L0,L1,sigma)
    assert L<L0 and t<t0
    cut = cell_cut(t0,t1,tau,J,H,N)
    assert k < cut[0]
    expected = [(0,124),(0,4732),(17881,22610),(22489,22610)]
    for j, target in zip((1,f[34],f[36],H),expected):
        got = height_outer(t0,t1,j,H,N)
        assert got == target
    print("outer height ranges for 1,f34,f36,H",expected)
    check_zero_tau(t0,t1,sigma,H,N,f[28])


if __name__ == "__main__":
    main()
