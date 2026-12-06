#!/usr/bin/env python3
"""R9 independent actual-input verifier. CPython stdlib only; no inherited imports.

This authenticates the three raw fields against an immutable published archive,
then rebuilds all large integers. A correct algebraic anchor is explicitly NOT
reported as a complete physical-window mother witness.
"""
import argparse
import base64
import hashlib
import io
import itertools
import json
import re
from datetime import datetime, timezone
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
from time import perf_counter, process_time
from zipfile import ZipFile

PINS = {
    "axes.json": "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "bridge_case.json": "a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6",
    "compact_stock.txt": "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
}
ARCHIVE_SHA = "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
CHAIN = ["mixed_p2p3_low_complete", "interpolated_phases", "mixed_and_phase49",
         "residual_classes", "inverse_square_axis", "signed_height_phase",
         "weighted_complement", "192bit_order_factors", "primitive_divisor_gap",
         "common_order_bridge"]

def require(condition, message):
    if not condition:
        raise ValueError(message)

def quotient(x, y, label="nonexact division"):
    a, b = divmod(x, y)
    require(b == 0, label)
    return a

def sha(data):
    return hashlib.sha256(data).hexdigest()

def integer_id(n):
    return {"bits": abs(n).bit_length(), "sign": (n > 0) - (n < 0),
            "hex_sha256": sha(format(n, "x").encode())}

def v_at(n, p):
    require(n != 0 and p > 1, "valuation input")
    answer = 0
    while n % p == 0:
        n //= p
        answer += 1
    return answer

@cache
def cyclotomic3(n):
    """Subset inclusion-exclusion over prime divisors of the SMALL index n.

    This does not factor or search divisors of the actual residual norm R.
    It independently realizes Phi_n(3)=prod_{d|rad(n)}(3^(n/d)-1)^mu(d).
    """
    m, p, primes = n, 2, []
    while p*p <= m:
        if m % p == 0:
            primes.append(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        primes.append(m)
    numerator, denominator = 1, 1
    for flags in itertools.product((0, 1), repeat=len(primes)):
        squarefree_divisor = prod(p for p, use in zip(primes, flags) if use)
        term = pow(3, n//squarefree_divisor) - 1
        if sum(flags) % 2:
            denominator *= term
        else:
            numerator *= term
    return quotient(numerator, denominator, "cyclotomic subset identity")

def parse_stock(payload):
    """Strict independent token parser, not inherited literal_eval code."""
    text = payload.decode("ascii").strip()
    entry = re.compile(r"\(\s*['\"]([0-9a-f]+)['\"]\s*,\s*([0-9]+)\s*\)")
    require(text.startswith("[") and text.endswith("]"), "stock brackets")
    position, values = 1, []
    while position < len(text)-1:
        match = entry.match(text, position)
        if not match and text[position].isspace():
            position += 1
            continue
        require(match is not None, "stock entry grammar")
        raw, exponent = match.groups()
        require(int(exponent) > 0, "stock positive exponent")
        values.append(pow(int(raw, 16), int(exponent)))
        position = match.end()
        while position < len(text)-1 and text[position].isspace():
            position += 1
        if position < len(text)-1:
            require(text[position] == ",", "stock delimiter")
            position += 1
    require(len(values) == 37, "stock cardinality")
    return values

def authenticated_fields(parent_file):
    manifest = json.loads(parent_file.read_bytes())
    require(manifest["sha256"] == ARCHIVE_SHA, "archive identity")
    payload = base64.b64decode("".join(manifest["base64"]), validate=True)
    require(sha(payload) == ARCHIVE_SHA, "archive bytes")
    for component in CHAIN:
        with ZipFile(io.BytesIO(payload)) as archive:
            payload = archive.read("D13_fixed_U_" + component + ".zip")
    selected = {}
    with ZipFile(io.BytesIO(payload)) as archive:
        for sub, names in [("linked_slopes_13adic", ("axes.json", "compact_stock.txt")),
                           ("shallow_top_complement", ("bridge_case.json",))]:
            with ZipFile(io.BytesIO(archive.read("D13_fixed_U_" + sub + ".zip"))) as inner:
                for name in names:
                    selected[name] = inner.read(name)
    require({key: sha(value) for key, value in selected.items()} == PINS, "field bytes")
    return selected

def below_trace(integer_t, Q, S):
    """integer_t <= (sqrt(Q)+sqrt(Q+52*S))/2, using integer inequalities."""
    residual = integer_t*integer_t - 13*S
    return residual <= 0 or residual*residual <= integer_t*integer_t*Q

def trace_floor_ceil(Q, S):
    require(Q > 0 and S > 0, "trace positive radicands")
    floor = (isqrt(Q) + isqrt(Q + 52*S))//2
    if below_trace(floor + 1, Q, S):
        floor += 1
    require(below_trace(floor, Q, S) and not below_trace(floor + 1, Q, S), "trace bracket")
    residual = floor*floor - 13*S
    equal = residual >= 0 and residual*residual == floor*floor*Q
    return floor, floor + (not equal)

def head_check(U, B):
    exponents = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
    markers = (73, 1181, 29, 5501, 53, 956353, 5301533)
    inert = (7, 11, 19, 23, 31, 101399)
    require(U % 64 == 27 and U % 3 == 2 and B < U <= isqrt(2*B*B + 25), "original heads")
    matrix = []
    for i, exponent in enumerate(exponents, 1):
        row = []
        for j, prime in enumerate(markers, 1):
            residue = (pow(U, 2, prime*prime) - pow(3, exponent, prime*prime)) % (prime*prime)
            valuation = 0 if residue % prime else (1 if residue else 2)
            require(valuation == (i & j).bit_count() % 2, "49 exact valuation pattern")
            row.append(valuation)
        for prime in inert:
            require(pow(U, 2, prime) != pow(3, exponent, prime), "42 inert nondivisibilities")
        matrix.append(row)
    return matrix

def stock_gate(d, t, F, G, N):
    if min(d, t) <= 0:
        return None
    tau = v_at(t, 3)
    if not 0 <= tau <= 22610:
        return None
    J = gcd(d, F*G)
    if J not in (F, G):
        return None
    e, remainder_d = divmod(d, pow(3, 22610 - tau)*J)
    k, remainder_t = divmod(t, pow(3, tau)*(F*G//J))
    if remainder_d or remainder_t or e*k != N:
        return None
    return {"tau": tau, "J": J, "e": e, "k": k}

def replay(raw):
    require({key: sha(value) for key, value in raw.items()} == PINS, "raw pins")
    rows = json.loads(raw["axes.json"])
    require(len(rows) == 2, "two anchors")
    B, g = pow(3, 92378), pow(3, 22610)
    A, S = quotient(B-g, 2), quotient(B+g, 2)
    factors = parse_stock(raw["compact_stock.txt"])
    require(prod(factors)*g == S, "full stock product")
    F, G = factors[34], factors[36]
    require(F == cyclotomic3(15504), "actual f34")
    require(5302369*G == cyclotomic3(139536), "actual f36 cofactor")
    H, N = F*G, quotient(S, g*F*G)
    require(gcd(F,G) == gcd(H,N) == gcd(H,78) == gcd(N,3) == 1, "stock coprimalities")
    L0, L1 = (int(z, 16) for z in json.loads(raw["bridge_case.json"])["bridge"])
    require(L0 < L1 < 0, "two ordered physical L endpoints")
    values, anchors = [], []
    for index, row in enumerate(rows):
        a = int(row["a_hex"], 16)
        d = row["q"]*pow(3, row["ell"])*prod(cyclotomic3(j) for j in row["J"])
        b, t = quotient(A,a), quotient(S,d)
        L, T, M, V = b-13*a, t-13*d, b+13*a, t+13*d
        U = quotient(169*a*a+b*b+169*d*d+t*t, 26)
        require(integer_id(U)["hex_sha256"] == row["expected_U_hex_sha256"], "complete receiver identity")
        require(U % 2**32 == (1694572635,337744603)[index], "receiver label")
        sigma, Omega = 26*(U-B), 26*(U+B)
        require(a*b == A and d*t == S and L*L+T*T == sigma, "products and negative circle")
        require(M*M+V*V == Omega and M*M-L*L == 52*A and V*V-T*T == 52*S, "positive circle and ordered differences")
        require(((M-L)//26,(M+L)//2,(V-T)//26,(V+T)//2) == (a,b,d,t), "four inverse values")
        require((M-L)%26 == (M+L)%2 == (V-T)%26 == (V+T)%2 == 0, "all four inverse cuts")
        x, y = quotient(3*L+2*T,26), quotient(3*T-2*L,26)
        require(x*x+y*y == quotient(U-B,2), "original 13 direction")
        matrix = head_check(U,B)
        stock = stock_gate(d,t,F,G,N)
        require(stock is not None, "actual frozen stock")
        anchor = dict(a=a,b=b,d=d,t=t,L=L,T=T,M=M,V=V,U=U,sigma=sigma,Omega=Omega,**stock)
        values.append(anchor)
        anchors.append({"anchor":index,"receiver_label":U%2**32,"U":integer_id(U),
                        "all_algebraic_and_stock_gates":True,"tau":stock["tau"],
                        "J":"F" if stock["J"]==F else "G","exact_ek_equals_N":True,
                        "marker_valuation_matrix":matrix,"42_inert_gates":True,
                        "fixed_L_window":L0<=L<=L1,"same_complete_U_as_target":index==0})
    X = values[0]
    require(values[1]["U"] != X["U"], "distinct full receivers")
    sigma, Omega, U = X["sigma"], X["Omega"], X["U"]
    require(A%32==16 and S%2==1 and S%13!=0 and sigma%64==20,
            "universal mother normalization residue hypotheses")
    C = quotient(sigma,676)
    u = quotient(5*X["L"]+12*X["T"],338)
    v = quotient(5*X["T"]-12*X["L"],338)
    require(u*u+v*v==C and gcd(u,v)==1 and u%2==1 and v%4==2, "canonical primitive negative seed")
    D7 = 4928280609526098125606605
    R = quotient(C,D7)
    require(gcd(C,26*B)==gcd(C,Omega)==gcd(R,A*S*D7)==1, "actual norm support gcds")
    require(gcd(X["a"]**2+X["d"]**2,X["b"]**2+X["t"]**2)==1, "original root norm coprimality")
    t0 = trace_floor_ceil(sigma-L0*L0,S)[1]
    t1 = trace_floor_ceil(sigma-L1*L1,S)[0]
    require(t0 <= t1, "two ordered literal t endpoints")
    require(integer_id(t0)["hex_sha256"]=="5a21493be1eec9651aeba00aa72b5e931d6f92eb241d855eba391da88c9d2a69", "literal lower t endpoint")
    require(integer_id(t1)["hex_sha256"]=="182258dcf2cf08595543836c6755483a020558518c9a4b5753350d388b9b2bf9", "literal upper t endpoint")
    require(X["L"]<L0 and X["t"]<t0, "anchor below BOTH physical windows")
    for report, axis in zip(anchors,values):
        report["fixed_literal_t_window"] = t0 <= axis["t"] <= t1
        report["complete_physical_mother_witness"] = all((report["same_complete_U_as_target"],report["fixed_L_window"],report["fixed_literal_t_window"]))
    Nplus = quotient(Omega,8)
    require(v_at(Nplus,13)==1, "actual positive norm has exactly one 13 direction")
    require(gcd(X["M"],X["V"])==34 and v_at(Omega,2)==3 and v_at(Omega,17)==2, "positive seed content")
    xi_re, xi_im = quotient(X["M"]+X["V"],68), quotient(X["V"]-X["M"],68)
    zeta_re,zeta_im = 15*xi_re-8*xi_im,8*xi_re+15*xi_im
    require(zeta_re*zeta_re+zeta_im*zeta_im==Nplus and gcd(zeta_re,zeta_im)==1, "positive primitive seed")
    W0_re,W0_im = 2*(zeta_re-zeta_im),2*(zeta_re+zeta_im)
    require(W0_re*W0_re+W0_im*W0_im==Omega, "positive-circle control")
    circle_only = {"both_positive_circle_coordinates_integer":min(W0_re,W0_im)>0,
                   "both_norms_correct":True,"ordered_A_difference":W0_re*W0_re-X["L"]**2==52*A,
                   "inverse_a_cut":(W0_re-X["L"])%26==0,
                   "inverse_d_cut":(W0_im-X["T"])%26==0}
    require(not circle_only["ordered_A_difference"] and not circle_only["inverse_a_cut"] and not circle_only["inverse_d_cut"], "circle-only must be rejected")
    d_bad,t_bad = quotient(X["d"],3),3*X["t"]
    require(d_bad*t_bad==S and stock_gate(d_bad,t_bad,F,G,N) is not None, "perturbed stock positive control")
    T_bad=t_bad-13*d_bad
    require(X["L"]**2+T_bad*T_bad!=sigma, "perturbed stock negative norm control")
    iota=(-u*pow(v,-1,R))%R
    Eplus,Eminus=gcd(R,X["L"]+iota*T_bad),gcd(R,X["L"]-iota*T_bad)
    require(Eplus==Eminus==1, "gcd product requires original circle")
    constants=dict(B=B,g=g,A=A,S=S,F=F,G=G,H=H,N=N,L0=L0,L1=L1,t0=t0,t1=t1,C=C,D7=D7,R=R,u=u,v=v,Nplus=Nplus,
                   xi_re=xi_re,xi_im=xi_im,zeta_re=zeta_re,zeta_im=zeta_im,W0_re=W0_re,W0_im=W0_im,**X)
    receipt={"status":"PASS","input_sha256":PINS,"anchors":anchors,
             "exact_fixed_endpoint_identities":{name:integer_id(constants[name]) for name in ("L0","L1","t0","t1")},
             "norms":{name:integer_id(constants[name]) for name in ("U","C","R","Nplus","Omega")},
             "stock_bits":{name:constants[name].bit_length() for name in ("F","G","H","N")},
             "two_circle_only_negative_control":circle_only,
             "d_div_3_t_mul_3_control":{"stock_and_products":True,"target_circle":False,"Eplus":Eplus,"Eminus":Eminus},
             "same_label_U_plus_2pow32_control":{"same_label":(U+2**32)%2**32==1694572635,"same_full_receiver":False},
             "negative_source_normalization_primitive":True,"positive_source_normalization_primitive":True,
             "gcd_negative_positive_norms":gcd(C,Nplus),"new_full_physical_axis":None,
             "factor_scan":False,"R_nonpower_reproved":False}
    return receipt, constants

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path)
    p.add_argument("--authenticated-parent",type=Path)
    p.add_argument("--receipt",type=Path,default=Path("source_replay_receipt.json"))
    p.add_argument("--constants",type=Path,default=Path("reconstructed_constants.json"))
    p.add_argument("--extract-to",type=Path)
    args=p.parse_args()
    started_at=datetime.now(timezone.utc).isoformat()
    wall,cpu=perf_counter(),process_time()
    require(bool(args.inputs) != bool(args.authenticated_parent), "supply exactly one input route")
    if args.inputs:
        raw={name:(args.inputs/name).read_bytes() for name in PINS}
    else:
        raw=authenticated_fields(args.authenticated_parent)
    if args.extract_to:
        args.extract_to.mkdir(parents=True,exist_ok=True)
        for name,value in raw.items():
            (args.extract_to/name).write_bytes(value)
    receipt,constants=replay(raw)
    args.constants.write_text(json.dumps({key:format(value,"x") for key,value in constants.items()},indent=2)+"\n")
    receipt.update(started_at_UTC=started_at,finished_at_UTC=datetime.now(timezone.utc).isoformat(),
                   wall_seconds=perf_counter()-wall,cpu_seconds=process_time()-cpu,
                   exact_constants_file=args.constants.name)
    args.receipt.write_text(json.dumps(receipt,indent=2)+"\n")
    print(json.dumps(receipt,indent=2))

if __name__=="__main__":
    main()
