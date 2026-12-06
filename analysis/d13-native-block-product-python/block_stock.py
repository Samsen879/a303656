#!/usr/bin/env python3
"""Exact signed (633313,17) eleven-address stock receipt. Standard library only."""
from ast import literal_eval
from base64 import b64decode
from hashlib import sha256
from io import BytesIO
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path
from sys import argv
from zipfile import ZipFile

CHAIN = """mixed_p2p3_low_complete interpolated_phases mixed_and_phase49
residual_classes inverse_square_axis signed_height_phase weighted_complement
192bit_order_factors primitive_divisor_gap common_order_bridge""".split()

def hx(n):
    return sha256(format(n, "x").encode()).hexdigest()

def pinned(raw, digest):
    assert sha256(raw).hexdigest() == digest
    return raw

def member(raw, name):
    with ZipFile(BytesIO(raw)) as z:
        return z.read(name)

def exact(a, b):
    q, r = divmod(a, b)
    assert r == 0
    return q

def phi3(order):
    ps = [p for p in range(2, order+1) if order % p == 0
          and all(p % d for d in range(2, isqrt(p)+1))]
    top, bottom = 1, 1
    for mask in range(1 << len(ps)):
        degree = order // prod(p for i, p in enumerate(ps) if mask >> i & 1)
        v = 3**degree-1
        if mask.bit_count() & 1:
            bottom *= v
        else:
            top *= v
    return exact(top, bottom)

def fold(m, terms):
    result = 1 % m
    for a in terms:
        result = result*a % m
    return result

def summary(m, n, blocks, whole):
    if m <= 1 or n < 0:
        return False
    cursor = 0
    for lo, hi, r in blocks:
        if not (lo == cursor < hi <= n and 0 <= r < m):
            return False
        cursor = hi
    return cursor == n and fold(m, (r for _, _, r in blocks)) == whole and gcd(whole, m) == 1

def literal(m, terms, blocks, whole):
    return summary(m, len(terms), blocks, whole) and all(
        r == fold(m, terms[lo:hi]) for lo, hi, r in blocks)

def reference(archive, receipt, handoff):
    raw = pinned(archive, "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957")
    r = loads(pinned(receipt, "9f3684ab30566534272e2b736c2d17a65f3c89074190045733fe4a2d08d2fb8c"))
    h = loads(pinned(handoff, "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"))
    for key in CHAIN:
        raw = member(raw, f"D13_fixed_U_{key}.zip")
    linked = member(raw, "D13_fixed_U_linked_slopes_13adic.zip")
    axes = loads(pinned(member(linked, "axes.json"),
        "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"))
    stock = pinned(member(linked, "compact_stock.txt"),
        "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6")
    shallow = member(raw, "D13_fixed_U_shallow_top_complement.zip")
    bridge = loads(pinned(member(shallow, "bridge_case.json"),
        "a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6"))
    L0, L1 = (int(s, 16) for s in bridge["bridge"])
    assert L0 <= L1 < 0
    f = [int(s, 16)**e for s, e in literal_eval(stock.decode())]
    m, H = f[31], f[34]*f[36]
    assert m.bit_length() == 3635
    assert hx(m) == "380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"

    g, B = 3**22610, 3**92378
    A, S = (B-g)//2, (B+g)//2
    assert g*prod(f) == S
    N = exact(S, g*H)
    assert hx(N) == h["original_N_sha256"]
    axis = axes[0]
    a = int(axis["a_hex"], 16)
    d = axis["q"]*3**axis["ell"]*prod(phi3(j) for j in axis["J"])
    L, T = exact(A,a)-13*a, exact(S,d)-13*d
    x, y = exact(3*L+2*T,26), exact(3*T-2*L,26)
    U = B+2*(x*x+y*y)
    C = 26*(U-B)
    assert L < 0 < T and L*L+T*T == C
    assert hx(U) == axis["expected_U_hex_sha256"]
    assert (r["j"], r["key"], r["state"], r["owner_shapes"]) == (1,[633313,17],1,[[31],[31,31]])
    assert U % 2**32 == r["receiver"] == h["receiver_U_tag"] == 1694572635
    E = r["E"]
    assert E == h["denominator"]*633313
    Q = exact(N,E)
    u0, u1, step = r["band"]
    elo, ehi = h["e_inclusive"]
    assert step == 279072 and (u1-u0) % step == 0
    assert E*(u0-step) < elo <= E*u0 <= E*u1 <= ehi < E*(u1+step)
    us = [u0+step*i for i in range(11)]
    assert us[-1] <= u1 and all(E*u % 32 == 17 for u in us)
    e0, e1 = E*us[0], E*us[-1]
    k0, k1 = -(-N//e1), N//e0
    assert k0 <= k1

    def keep(u):
        if gcd(u, 286) != 1:
            return "inverse-unresolved"
        T = (g*Q*pow(u,-1,286)-13*H*E*u) % 286
        ls = [l for l in range(286) if (l*l+T*T-C) % 286 == 0]
        ms = [v for v in range(286) if (v*v+T*T-C-52*A) % 286 == 0]
        for l in ls:
            for v in ms:
                if (v-l)%26 or (v+l)%2 or (3*l+2*T)%26 or (3*T-2*l)%26:
                    continue
                a, x, y = (v-l)//26, (3*l+2*T)//26, (3*T-2*l)//26
                if (2*(x*x+y*y)-(U-B))%22 == 0 and (
                    2*((x+3*a)**2+(y-2*a)**2)-(U-g))%22 == 0:
                    return "pass"
        return "empty"

    statuses = list(map(keep, us))
    assert [i for i,s in enumerate(statuses) if s == "pass"] == [0,3,7,10]
    assert [i for i,s in enumerate(statuses) if s == "inverse-unresolved"] == [5,9]
    terms = [1 if s == "empty" else u for s,u in zip(statuses,us)]
    blocks = [
        (0,4,46732912767269453016317652028846434539115880705),
        (4,8,46732912767269453559280606718377816511794031137),
        (8,11,46732912767269453981585127032457782431687625473),
    ]
    whole = prod(terms) % m
    assert literal(m, terms, blocks, whole)
    for start, stop in [(8,10), (7,11)]:
        trial = blocks[:2]+[(start,stop,prod(terms[start:stop]) % m)]
        residue = prod(v for _,_,v in trial) % m
        assert gcd(residue,m) == 1 and not literal(m,terms,trial,residue)
        if stop == 10:
            assert literal(m,terms[:10],trial,residue)
    assert summary(15,1,[(0,1,1)],1) and not literal(15,[10],[(0,1,1)],1)
    assert not literal(15,[10],[(0,1,10)],10) and gcd(10,15) == 5

    print("signed key",r["key"], "retained", [i for i,s in enumerate(statuses) if s != "empty"])
    print("e endpoints",e0,e1)
    print("k endpoint hex SHA-256",hx(k0),hx(k1))
    print("L endpoint signed hex SHA-256",hx(L0),hx(L1))
    print("block receipts",blocks)
    print("whole",whole,"gcd",gcd(whole,m))
    print("omission, overlap, forged residue, and faithful nonunit rejected")

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    parent, receipt, handoff = (Path(f).read_bytes() for f in argv[1:])
    archive = b64decode("".join(loads(parent)["base64"]), validate=True)
    reference(archive, receipt, handoff)
