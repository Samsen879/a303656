#!/usr/bin/env python3
"""Read #2691's pinned archive and regenerate only #3337's f34 control."""
import argparse
import ast
import hashlib
import io
import json
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile

PR_HEAD = "8fcbe8146302cfdbd4dc849e9e5ee168fe914e4a"
ROOT = "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
INPUTS = {
    "axes.json": "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "bridge_case.json": "a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6",
    "compact_stock.txt": "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
}
CHAIN = ("mixed_p2p3_low_complete", "interpolated_phases", "mixed_and_phase49",
         "residual_classes", "inverse_square_axis", "signed_height_phase",
         "weighted_complement", "192bit_order_factors", "primitive_divisor_gap",
         "common_order_bridge")
RECEIPT_DIGEST = "0ef84c53bde3ca6b0e13d87ec3c965efa4201e8d5dbea47683494a55a9e8ad5c"

def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def hx(n):
    return digest(format(n, "x").encode("ascii"))


def read_nested(data, key):
    with ZipFile(io.BytesIO(data)) as archive:
        return archive.read(key)


def fields(path):
    data = path.read_bytes()
    assert digest(data) == ROOT
    for stage in CHAIN:
        data = read_nested(data, f"D13_fixed_U_{stage}.zip")
    linked = read_nested(data, "D13_fixed_U_linked_slopes_13adic.zip")
    shallow = read_nested(data, "D13_fixed_U_shallow_top_complement.zip")
    data = {
        "axes.json": read_nested(linked, "axes.json"),
        "compact_stock.txt": read_nested(linked, "compact_stock.txt"),
        "bridge_case.json": read_nested(shallow, "bridge_case.json"),
    }
    assert {name: digest(raw) for name, raw in data.items()} == INPUTS
    return data


def exact(n, d):
    q, r = divmod(n, d)
    assert r == 0
    return q


def cyclotomic_3(n):
    primes = [p for p in range(2, n+1) if n % p == 0
              and all(p % j for j in range(2, isqrt(p)+1))]
    pos, neg = 1, 1
    for mask in range(1 << len(primes)):
        d = prod(p for i, p in enumerate(primes) if (mask >> i) & 1)
        value = 3**(n//d)-1
        if mask.bit_count() % 2:
            neg *= value
        else:
            pos *= value
    return exact(pos, neg)


def ceil_sqrt(n):
    y = isqrt(n)
    return y + (y*y < n)


def t_floor(Q, S):
    # For positive t, t <= (sqrt(Q)+sqrt(Q+52 S))/2 iff this holds.
    def below(t):
        z = t*t-13*S
        return z < 0 or z*z <= Q*t*t
    y = (isqrt(Q) + isqrt(Q+52*S))//2
    y += below(y+1)
    assert below(y) and not below(y+1)
    return y


def receipt():
    raw = Path(__file__).with_name("upstream-3337-receipt.json").read_bytes()
    assert digest(raw) == RECEIPT_DIGEST
    return json.loads(raw)


def compute(raw, upstream):
    g, B = 3**22610, 3**92378
    A, S = (B-g)//2, (B+g)//2
    f = [int(p, 16)**e for p, e in ast.literal_eval(raw["compact_stock.txt"].decode())]
    F, G = f[34], f[36]
    H = F*G
    assert F == cyclotomic_3(15504) and 5302369*G == cyclotomic_3(139536)
    assert prod(f)*g == S
    N = exact(S,g*H)

    anchor = json.loads(raw["axes.json"])[0]
    a0 = int(anchor["a_hex"],16)
    b0 = exact(A,a0)
    d0 = anchor["q"]*3**anchor["ell"]*prod(cyclotomic_3(j) for j in anchor["J"])
    ta = exact(S,d0)
    La, Ta = b0-13*a0, ta-13*d0
    x, y = exact(3*La+2*Ta,26), exact(3*Ta-2*La,26)
    U = B+2*(x*x+y*y)
    assert U % 2**32 == 1694572635 and hx(U) == anchor["expected_U_hex_sha256"]
    sig = 26*(U-B)
    assert La*La+Ta*Ta == sig

    L0, L1 = (int(z,16) for z in json.loads(raw["bridge_case.json"])["bridge"])
    Q0, Q1 = sig-L0*L0, sig-L1*L1
    W = Q1-Q0
    V0, V1 = ceil_sqrt(Q0+52*S), isqrt(Q1+52*S)
    t0 = t_floor(Q0,S)
    if (t0*t0-13*S)**2 != Q0*t0*t0 or t0*t0 < 13*S:
        t0 += 1
    t1 = t_floor(Q1,S)
    assert [hx(V0), hx(V1)] == upstream["V_endpoint_hex_sha256"]
    assert [hx(t0), hx(t1)] == upstream["t_endpoint_hex_sha256"]

    original, = [row for row in upstream["original_controls"] if row["J"] == 34]
    assert original["tau"] == original["depth"] == 4717
    tau, k = 4717, f[15]
    assert k == 23229617
    e = exact(N,k)
    d, t = 3**(22610-tau)*F*e, 3**tau*G*k
    T, V = t-13*d, t+13*d
    assert d*t == S and hx(V) == original["V_sha256"] and gcd(d,H) == F
    assert L0 <= L1 < 0 < T and Q0 <= T*T <= Q1 and V0 <= V <= V1 and t0 <= t <= t1
    assert gcd(T,H) == 1 and gcd(F,G) == 1 and gcd(H,g*N) == gcd(H,78) == 1
    traceUnit = exact(T,3**tau)
    assert traceUnit % 3 != 0 and (V-T) % 3**4718 == 0 and (V+T) % 3**4718 != 0
    P, Q = H*H, 3**246
    i = pow(T, -1, P)
    center = T+26*S*i
    assert (V-center) % (F*F) == (V+center) % (G*G) == 0
    assert P*3**245 <= W < P*Q and 2*V1 < P
    assert P-V > V1 and 0 < P-V < P
    assert original["modulus"] == 31 and original["residues"] == [11, 29]
    assert [(sig-T*T) % 31, (sig-T*T+52*A) % 31] == original["residues"]

    return dict(F=F,G=G,N=N,A=A,S=S,B=B,g=g,U=U,sigma=sig,L0=L0,L1=L1,
                V0=V0,V1=V1,t0=t0,t1=t1,d=d,t=t,T=T,V=V,i=i,traceUnit=traceUnit)


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archive", type=Path)
    args = ap.parse_args()
    data = compute(fields(args.archive), receipt())
    print("namespace NativeF34Data")
    print(f"/- #3337 {PR_HEAD}. Generated from the hash-pinned original archive. -/")
    for name, value in data.items():
        print(f"def {name} : Int := {'-' if value < 0 else ''}0x{abs(value):x}")
    print("end NativeF34Data")


if __name__ == "__main__":
    main()
