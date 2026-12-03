#!/usr/bin/env python3
"""Independent exact audit of the R9 all-source nonlinear coupling obstruction.

This script does not import any R8 implementation.  Its three frozen files are
authenticated, and all circle constants are rebuilt as integers.  It does not
factor or search for divisors of C, R, Omega, A, S, F, G, H, or N.  Trial division
below is only the elementary Mobius evaluation on the supplied SMALL cyclotomic
indices, never a norm-factor search.
"""
from argparse import ArgumentParser
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from time import perf_counter, process_time
import ast
import json

if not __debug__:
    raise SystemExit("Run without -O: assertions are certificate checks.")

PINS = {
    "axes.json": "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "bridge_case.json": "a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6",
    "compact_stock.txt": "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
}
D7 = 4928280609526098125606605


def exact(a, b):
    q, r = divmod(a, b)
    assert r == 0
    return q


def digest(n):
    return sha256(format(n, "x").encode()).hexdigest()


def summary(n):
    return {"sign": (n > 0) - (n < 0), "bits": abs(n).bit_length(),
            "hex_sha256": digest(n)}


def mobius(n):
    count = 0
    p = 2
    while p*p <= n:
        if n % p == 0:
            n //= p
            count += 1
            if n % p == 0:
                return 0
        p += 1
    if n > 1:
        count += 1
    return (-1)**count


def phi3(n):
    divisors = sorted({d for a in range(1, isqrt(n)+1) if n % a == 0
                       for d in (a, n//a)})
    numerator = denominator = 1
    for d in divisors:
        mu = mobius(n//d)
        if mu == 1:
            numerator *= 3**d-1
        elif mu == -1:
            denominator *= 3**d-1
    return exact(numerator, denominator)


def trace_bounds(Q, S):
    """floor and ceil of (sqrt(Q)+sqrt(Q+52S))/2, certified by squaring."""
    z = isqrt((Q+26*S+isqrt(Q*(Q+52*S)))//2)
    left = z*z-13*S
    at_integer = left >= 0 and left*left == Q*z*z
    assert left < 0 or left*left <= Q*z*z
    right = (z+1)*(z+1)-13*S
    assert right > 0 and right*right > Q*(z+1)*(z+1)
    return z, z+(not at_integer)


def load_inputs(folder):
    raw = {name: (folder/name).read_bytes() for name in PINS}
    assert {name: sha256(blob).hexdigest() for name, blob in raw.items()} == PINS
    row = json.loads(raw["axes.json"])[0]
    B, g = 3**92378, 3**22610
    A, S = (B-g)//2, (B+g)//2
    a = int(row["a_hex"], 16)
    d = row["q"] * 3**row["ell"] * prod(phi3(j) for j in row["J"])
    b, t = exact(A, a), exact(S, d)
    L, T, M, V = b-13*a, t-13*d, b+13*a, t+13*d
    U = exact(169*a*a+b*b+169*d*d+t*t, 26)
    assert digest(U) == "484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf"
    assert U % 2**32 == 1694572635
    sigma, Omega = 26*(U-B), 26*(U+B)
    assert L*L+T*T == sigma and M*M+V*V == Omega
    assert M*M-L*L == 52*A and V*V-T*T == 52*S
    assert (M-L)//26 == a and (M+L)//2 == b
    assert (V-T)//26 == d and (V+T)//2 == t
    assert (3*L+2*T) % 26 == (3*T-2*L) % 26 == 0
    C = exact(sigma, 676)
    R = exact(C, D7)
    assert gcd(C, Omega) == 1 and gcd(C, 6*11*31) == 1
    beta = exact(5*L+12*T, 338), exact(5*T-12*L, 338)
    assert beta[0]*beta[0]+beta[1]*beta[1] == C and gcd(*beta) == 1
    f = [int(h, 16)**e for h, e in ast.literal_eval(raw["compact_stock.txt"].decode())]
    assert prod(f)*g == S
    F, G = f[34], f[36]
    assert F == phi3(15504) and 5302369*G == phi3(139536)
    H, N = F*G, exact(S, g*F*G)
    assert gcd(F, G) == gcd(H, N) == gcd(H, 78) == 1
    tau = 3124
    e = exact(d, 3**(22610-tau)*F)
    k = exact(t, 3**tau*G)
    assert e*k == N
    L0, L1 = [int(z, 16) for z in json.loads(raw["bridge_case.json"])["bridge"]]
    t0 = trace_bounds(sigma-L0*L0, S)[1]
    t1 = trace_bounds(sigma-L1*L1, S)[0]
    assert L < L0 < L1 < 0 < T and t < t0 < t1
    return locals()


def add(f, g, scale=1):
    h = [0]*max(len(f), len(g))
    for i, a in enumerate(f):
        h[i] += a
    for i, a in enumerate(g):
        h[i] += scale*a
    return h


def multiply(f, g):
    h = [0]*(len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            h[i+j] += a*b
    return h


def sextic(L, T, M, V, u, v):
    """Coefficient i means p^i q^(6-i), with half-angle multiplier u/v."""
    return [
        L*T*v**4-M*V*u*v**3,
        (L*L-T*T)*v**4+(V*V-M*M)*u*u*v*v,
        L*T*(2*u*u*v*v-v**4)+M*V*(u**3*v-2*u*v**3),
        2*u*u*v*v*(L*L-M*M-T*T+V*V),
        L*T*(u**4-2*u*u*v*v)+M*V*(2*u**3*v-u*v**3),
        (L*L-T*T)*u**4+(V*V-M*M)*u*u*v*v,
        -L*T*u**4+M*V*u**3*v,
    ]


def check_identity(L, T, M, V, u, v):
    d0 = [1, 0, 1]
    d1 = [v*v, 0, u*u]
    ln = [L, -2*T, -L]
    mn = [M*v*v, -2*V*u*v, -M*u*u]
    d0sq, d1sq = multiply(d0, d0), multiply(d1, d1)
    numerator = multiply(multiply(mn, mn), d0sq)
    numerator = add(numerator, multiply(multiply(ln, ln), d1sq), -1)
    numerator = add(numerator, multiply(d0sq, d1sq), -(M*M-L*L))
    coefficients = sextic(L, T, M, V, u, v)
    assert numerator == [0]+[4*z for z in coefficients]+[0]
    return coefficients


def projective_values(coefficients, prime):
    values = [sum(a*pow(x, j, prime) for j, a in enumerate(coefficients)) % prime
              for x in range(prime)]
    values.append(coefficients[-1] % prime)  # p:q=1:0
    return values


def trim(f):
    while len(f) > 1 and f[-1] == 0:
        f.pop()
    return f


def poly_rem(f, g, prime):
    f = trim([a % prime for a in f])
    g = trim([a % prime for a in g])
    assert g != [0]
    inverse = pow(g[-1], -1, prime)
    while f != [0] and len(f) >= len(g):
        degree = len(f)-len(g)
        a = f[-1]*inverse % prime
        for i, b in enumerate(g):
            f[i+degree] = (f[i+degree]-a*b) % prime
        trim(f)
    return f


def poly_gcd(f, g, prime):
    f, g = trim(f[:]), trim(g[:])
    while g != [0]:
        f, g = g, poly_rem(f, g, prime)
    inverse = pow(f[-1], -1, prime)
    return [(a*inverse) % prime for a in f]


def poly_pow(f, exponent, modulus, prime):
    out = [1]
    f = poly_rem(f, modulus, prime)
    while exponent:
        if exponent & 1:
            out = poly_rem(multiply(out, f), modulus, prime)
        exponent //= 2
        if exponent:
            f = poly_rem(multiply(f, f), modulus, prime)
    return out


def irreducible_sextic_certificate(coefficients, prime):
    """Rabin criterion for degree6: gcds at 6/2,6/3 and x^(p^6)=x."""
    inverse = pow(coefficients[-1] % prime, -1, prime)
    f = [(z*inverse) % prime for z in coefficients]
    assert len(f) == 7 and f[-1] == 1
    powers = {}
    x = [0, 1]
    residue = x
    for i in range(1, 7):
        residue = poly_pow(residue, prime, f, prime)
        if i in (2, 3, 6):
            powers[str(i)] = residue
    differences = {i: trim([a % prime for a in add(powers[i], x, -1)])
                   for i in ("2", "3", "6")}
    g2 = poly_gcd(f, differences["2"], prime)
    g3 = poly_gcd(f, differences["3"], prime)
    assert g2 == g3 == [1] and differences["6"] == [0]
    return {"monic_polynomial": f, "frobenius_powers": powers,
            "gcd_degree2": g2, "gcd_degree3": g3, "frobenius_degree6_identity": True}


def graph_point(data, p, q, cn, cd):
    u, v = cd-cn, cd+cn
    Ls, Ts, Ms, Vs = (data[k] for k in ("L", "T", "M", "V"))
    d0, d1 = p*p+q*q, u*u*p*p+v*v*q*q
    L = Fraction(Ls*(q*q-p*p)-2*Ts*p*q, d0)
    T = Fraction(Ts*(q*q-p*p)+2*Ls*p*q, d0)
    M = Fraction(Ms*(v*v*q*q-u*u*p*p)-2*Vs*u*v*p*q, d1)
    V = Fraction(Vs*(v*v*q*q-u*u*p*p)+2*Ms*u*v*p*q, d1)
    assert L*L+T*T == data["sigma"] and M*M+V*V == data["Omega"]
    coupling = M*M-L*L-52*data["A"]
    assert V*V-T*T-52*data["S"] == -coupling
    checks = {
        "strict_original_L_window": data["L0"] < L < data["L1"],
        "strict_original_t_lower_trace": T*data["t0"] > data["t0"]**2-13*data["S"],
        "strict_original_t_upper_trace": T*data["t1"] < data["t1"]**2-13*data["S"],
        "positive_T_M_V": min(T, M, V) > 0,
    }
    return {"x": [p, q], "c": [cn, cd], "checks": checks,
            "coupling_sign": (coupling > 0)-(coupling < 0),
            "coupling_numerator": summary(coupling.numerator),
            "coupling_denominator": summary(coupling.denominator)}


def gaussian_product(z, w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def actual_nonlinear_control(data):
    """One prescribed R8 circle divisor, reconstructed, not scanned."""
    gamma = (1, 0)
    for z in ((2, 7), (4, -41), (5, 74)):
        gamma = gaussian_product(gamma, z)
    small = 494765441
    assert gamma[0]*gamma[0]+gamma[1]*gamma[1] == small
    beta = data["beta"]
    num = gaussian_product(beta, (gamma[0], -gamma[1]))
    quotient = exact(num[0], small), exact(num[1], small)
    target = gaussian_product(gamma, (quotient[0], -quotient[1]))
    L, T = 10*target[0]-24*target[1], 24*target[0]+10*target[1]
    if T < 0:
        target, L, T = (-target[0], -target[1]), -L, -T
    assert L*L+T*T == data["sigma"]
    assert data["L0"] < L < data["L1"] and T > 0
    assert (3*L+2*T) % 26 == (3*T-2*L) % 26 == 0
    assert T*data["t0"] > data["t0"]**2-13*data["S"]
    assert T*data["t1"] < data["t1"]**2-13*data["S"]
    nr, ni = gaussian_product(target, (beta[0], -beta[1]))
    common = gcd(data["C"], gcd(nr, ni))
    h, X, Y = data["C"]//common, nr//common, ni//common
    assert h == data["C"]//small and X*X+Y*Y == h*h
    assert gcd(h, gcd(X, Y)) == 1 and Y != 0
    p, q = 259, 200
    K = h*(p*p+q*q)+2*X*p*q
    P = X*(p*p+q*q)+2*h*p*q
    Q = Y*(q*q-p*p)
    cancel = gcd(K, gcd(P, Q))
    D = K//cancel
    assert P*P+Q*Q == K*K
    assert gcd(D, data["R"]) == gcd(p*q, data["R"]) == 1
    Wnum = gaussian_product((data["M"], data["V"]), (P, Q))
    positive = Fraction(Wnum[0], K), Fraction(Wnum[1], K)
    assert min(positive) > 0 and sum(w*w for w in positive) == data["Omega"]
    mismatch = positive[0]**2-L*L-52*data["A"]
    assert mismatch != 0
    QA, QS = L*L+52*data["A"], T*T+52*data["S"]
    assert QA % 11 == 10 and QS % 11 == 2
    return {"h": "C/494765441", "c": [p, q],
            "negative_integer_circle_and_both_strict_windows": True,
            "negative_original_26_direction": True,
            "positive_circle_norm_exact": True, "positive_coordinates": True,
            "positive_phase_R_denominator": 1,
            "positive_phase_denominator": summary(D),
            "positive_M_denominator": summary(positive[0].denominator),
            "positive_V_denominator": summary(positive[1].denominator),
            "coupling_nonzero": summary(mismatch.numerator),
            "original_R1_mod11": QA % 11, "auxiliary_V_square_mod11": QS % 11,
            "full_mother_axis": False}


def verify(folder, output):
    wall, cpu = perf_counter(), process_time()
    start = datetime.now(timezone.utc).isoformat()
    data = load_inputs(folder)
    L, T, M, V = (data[k] for k in ("L", "T", "M", "V"))
    assert [z % 11 for z in (L, T, M, V)] == [9, 1, 8, 5]
    assert [z % 43 for z in (L, T, M, V)] == [22, 26, 16, 27]
    u, v = -59, 459
    coefficients = check_identity(L, T, M, V, u, v)
    normalized_mod11 = [a*pow(v, -4, 11) % 11 for a in coefficients]
    assert normalized_mod11 == [7, 7, 3, 4, 4, 9, 2]
    values11 = projective_values(normalized_mod11, 11)
    assert values11 == [7, 3, 6, 7, 5, 1, 2, 2, 6, 9, 7, 2]
    assert all(values11)
    irreducibility11 = irreducible_sextic_certificate(normalized_mod11, 11)
    mod_tables = {}
    for prime in (11, 23, 43):
        counts, root_free, c_residues = [], [], []
        for lam in range(prime):
            reduced = [a % prime for a in sextic(L, T, M, V, lam, 1)]
            values = projective_values(reduced, prime)
            counts.append(sum(z == 0 for z in values))
            if all(values):
                root_free.append(lam)
                c_residues.append("infinity" if lam == prime-1
                                  else (1-lam)*pow(1+lam, -1, prime) % prime)
        mod_tables[str(prime)] = {"lambda_projective_root_counts": counts,
                                  "root_free_lambda_residues": root_free,
                                  "corresponding_c_residues": c_residues}
    assert mod_tables["11"]["root_free_lambda_residues"] == [3, 4, 5, 9, 10]
    assert mod_tables["43"]["root_free_lambda_residues"] == [3, 4, 5, 10, 11, 13, 14, 25, 26, 29, 31, 40]
    c2 = check_identity(L, T, M, V, -1, 3)
    normalized_mod43 = [a*pow(3, -4, 43) % 43 for a in c2]
    assert normalized_mod43 == [28, 23, 23, 29, 10, 4, 21]
    values43 = projective_values(normalized_mod43, 43)
    assert all(values43)
    irreducibility43 = irreducible_sextic_certificate(normalized_mod43, 43)
    brackets = []
    for cn, cd in ((647, 500), (259, 200), (162, 125)):
        controls = [graph_point(data, p, q, cn, cd) for p, q in ((-1, 2), (-8, 15))]
        assert [x["coupling_sign"] for x in controls] == [1, -1]
        assert all(all(x["checks"].values()) for x in controls)
        brackets.extend(controls)
    n = 341*data["C"]
    p, q = 259*n+3, 200*n+1
    assert gcd(p, q) == 1 and q % 341 == 1
    assert (p-3*q) % (11*data["C"]) == 0
    assert gcd(p*q*(p*p-q*q), data["C"]) == 1
    assert Fraction(259, 200) < Fraction(p, q) < Fraction(162, 125)
    control = actual_nonlinear_control(data)
    exact_values = {"encoding": "signed lowercase hexadecimal, no prefix",
                    "full_U": format(data["U"], "x"),
                    "cstar_sextic_coefficients_ascending": [format(z, "x") for z in coefficients],
                    "c2_sextic_coefficients_ascending": [format(z, "x") for z in c2],
                    "first_dense_parameter_numerator": format(p, "x"),
                    "first_dense_parameter_denominator": format(q, "x")}
    (output/"sextic_exact_values.json").write_text(json.dumps(exact_values, indent=2)+"\n")
    receipt = {
        "status": "PASS", "started_utc": start,
        "source_hashes": PINS, "full_U": summary(data["U"]),
        "receiver_short_tag": data["U"] % 2**32,
        "D": 13, "original_stock_anchor": {"J": "f[34]", "tau": 3124, "ek_equals_N": True},
        "full_original_anchor_positive_control": True,
        "anchor_inside_original_bridge": False,
        "seed_residues_mod11": [9, 1, 8, 5],
        "seed_residues_mod43": [22, 26, 16, 27],
        "exact_degree8_identity_checked_coefficientwise": True,
        "sextic_coefficient_order": "coefficient[i] multiplies p^i*q^(6-i)",
        "cstar": [259, 200], "lambda_cstar": [-59, 459],
        "cstar_normalized_mod11": normalized_mod11,
        "cstar_projective_values_mod11": values11,
        "cstar_irreducibility_mod11": irreducibility11,
        "c2_normalized_mod43": normalized_mod43,
        "c2_projective_values_mod43": values43,
        "c2_irreducibility_mod43": irreducibility43,
        "complete_fixed_small_field_tables": mod_tables,
        "real_physical_intersection_brackets": brackets,
        "dense_prohibited_sequence": "n=341*C*k; c_k=(259*n+3)/(200*n+1), k>=1",
        "first_dense_parameter_reduced": True,
        "first_dense_parameter_in_certified_real_intersection_interval": True,
        "actual_nonlinear_control": control,
        "theorem_status": "all rational negative phases excluded except +-1 for stated c residue classes",
        "no_unrestricted_source_coverage_claim": True,
        "no_factor_or_divisor_scan": True,
        "wall_seconds": perf_counter()-wall, "cpu_seconds": process_time()-cpu,
    }
    (output/"sextic_receipt.json").write_text(json.dumps(receipt, indent=2)+"\n")
    return receipt


def main():
    parser = ArgumentParser()
    parser.add_argument("--inputs", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("sextic_output"))
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    result = verify(args.inputs, args.output_dir)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
