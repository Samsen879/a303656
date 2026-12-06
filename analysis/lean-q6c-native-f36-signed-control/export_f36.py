#!/usr/bin/env python3
"""Generate the #3337 f36 certificate, leaving the f34 exporter untouched."""
import argparse
import ast
import importlib.util
import json
import re
from math import gcd, isqrt, prod
from pathlib import Path


def prior_exporter(directory):
    spec = importlib.util.spec_from_file_location("pinned_f34_helpers", directory / "export_f34.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def public_constants(helper, raw, upstream):
    g, B = 3**22610, 3**92378
    A, S = (B-g)//2, (B+g)//2
    f = [int(p,16)**e for p,e in ast.literal_eval(raw["compact_stock.txt"].decode())]
    F,G = f[34],f[36]
    assert prod(f)*g == S
    assert F == helper.cyclotomic_3(15504)
    assert 5302369*G == helper.cyclotomic_3(139536)
    H = F*G
    N = helper.exact(S,H*g)
    assert gcd(F,G) == gcd(H,g*N) == gcd(H,78) == 1

    anchor = json.loads(raw["axes.json"])[0]
    a = int(anchor["a_hex"],16)
    b = helper.exact(A,a)
    d = anchor["q"]*3**anchor["ell"]*prod(helper.cyclotomic_3(j) for j in anchor["J"])
    t = helper.exact(S,d)
    L,T = b-13*a,t-13*d
    x,y = helper.exact(3*L+2*T,26),helper.exact(3*T-2*L,26)
    U = B+2*(x*x+y*y)
    assert U%2**32 == 1694572635 and helper.hx(U) == anchor["expected_U_hex_sha256"]
    sigma = 26*(U-B)
    assert sigma == L*L+T*T
    L0,L1 = map(lambda s: int(s,16),json.loads(raw["bridge_case.json"])["bridge"])
    Q0,Q1 = sigma-L0*L0,sigma-L1*L1
    V0,V1 = helper.ceil_sqrt(Q0+52*S),isqrt(Q1+52*S)
    t0 = helper.t_floor(Q0,S)
    if (t0*t0-13*S)**2 != Q0*t0*t0 or t0*t0 < 13*S:
        t0 += 1
    t1 = helper.t_floor(Q1,S)
    assert list(map(helper.hx,(V0,V1))) == upstream["V_endpoint_hex_sha256"]
    assert list(map(helper.hx,(t0,t1))) == upstream["t_endpoint_hex_sha256"]
    return dict(F=F,G=G,N=N,A=A,S=S,B=B,g=g,U=U,sigma=sigma,L0=L0,L1=L1,
                V0=V0,V1=V1,t0=t0,t1=t1), f[18]


def f36(helper, base, e, upstream):
    F,G,N,S = (base[n] for n in ("F","G","N","S"))
    V0,V1,t0,t1 = (base[n] for n in ("V0","V1","t0","t1"))
    control, = [row for row in upstream["original_controls"] if row["J"] == 36]
    tau, delta = 17909,4701
    assert control["tau"] == tau and control["depth"] == delta
    assert e == 26226987237313
    scale, k = 3**delta,helper.exact(N,e)
    d,t = scale*G*e,3**tau*F*k
    T,V = t-13*d,t+13*d
    assert d*t == S and V0 <= V <= V1 and t0 <= t <= t1 and T > 0
    assert helper.hx(V) == control["V_sha256"]
    H = F*G
    assert gcd(d,H) == G and gcd(t,H) == F and gcd(T,H) == 1
    P = H*H
    i = pow(T,-1,P)
    A = T+26*S*i
    assert (V-A)%(G*G) == (V+A)%(F*F) == 0
    u, v = helper.exact(T,scale),helper.exact(V,scale)
    assert (u%3,v%3) == (2,1)
    assert (V+T)%(3*scale) == 0 and (V-T)%(3*scale) != 0
    assert (P-V)%3 != 0 and P-V > V1
    lo,hi = -(-V0//scale),V1//scale
    assert scale*(lo-1) < V0 <= scale*lo <= V <= scale*hi <= V1 < scale*(hi+1)
    assert (P-v)%3 == 0 and v+P > hi and 3*P-v > hi
    r0 = base["sigma"]-T*T
    r1 = r0+52*base["A"]
    assert control["modulus"] == 37 and control["residues"] == [8,8]
    assert [r0%37,r1%37] == control["residues"]
    return dict(rawV=V,inverse=i,reducedLo=lo,reducedHi=hi)


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archive",type=Path)
    ap.add_argument("unpacked_f34_bundle",type=Path)
    args = ap.parse_args()
    helper = prior_exporter(args.unpacked_f34_bundle)
    upstream = helper.receipt()
    base,e = public_constants(helper,helper.fields(args.archive),upstream)
    source = (args.unpacked_f34_bundle/"NativeF34Data.lean").read_text("ascii")
    decoded = {name:int(literal,16) for name,literal in re.findall(
        r"^def (\w+) : Int := (-?0x[0-9a-f]+)$",source,re.M)}
    assert all(decoded[name] == value for name,value in base.items())
    print("namespace NativeF36Data")
    print(f"/- #3337 {helper.PR_HEAD}. Authenticated original f36 control only. -/")
    for name,val in f36(helper,base,e,upstream).items():
        print(f"def {name} : Int := 0x{val:x}")
    print("end NativeF36Data")


if __name__ == "__main__":
    main()
