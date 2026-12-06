#!/usr/bin/env python3
"""One-sided finite-exponent certificates for the fixed original phase graph.

The inert-prime panel is fixed in advance.  No circle norm is factored and no
norm divisors are searched.  Signed exponents are retained in both the finite
circle values and anchor derivatives.  Bad reduction primes are not used.
"""
from argparse import ArgumentParser
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from time import perf_counter, process_time
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import verify_nonlinear_sextic as base

PANEL = [7, 11, 19, 23, 31, 43, 47, 59, 67, 71, 79, 83, 103, 107,
         127, 131, 139, 151, 163, 167, 179, 191, 199, 211, 223, 227, 239, 251]
MAX_ABS_EXPONENT = 63066
A_COEFF, B_COEFF = 1103, 1000


def is_prime(p):
    return p >= 2 and all(p % d for d in range(2, int(p**0.5)+1))


def multiply(z, w, p):
    return ((z[0]*w[0]-z[1]*w[1]) % p,
            (z[0]*w[1]+z[1]*w[0]) % p)


def phase(x, p):
    if x == p:
        return p-1, 0
    den = (1+x*x) % p
    assert den
    inverse = pow(den, -1, p)
    return (1-x*x)*inverse % p, 2*x*inverse % p


def scalar_image(z, p):
    s = (A_COEFF*A_COEFF+B_COEFF*B_COEFF) % p
    t = 2*A_COEFF*B_COEFF % p
    d = (B_COEFF*B_COEFF-A_COEFF*A_COEFF) % p
    K = (s+t*z[0]) % p
    assert K
    inv = pow(K, -1, p)
    out = ((s*z[0]+t)*inv % p, d*z[1]*inv % p)
    assert (out[0]*out[0]+out[1]*out[1]) % p == 1
    return out


def direct_power(z, n, p):
    if n < 0:
        z, n = (z[0], -z[1] % p), -n
    answer = (1, 0)
    while n:
        if n & 1:
            answer = multiply(answer, z, p)
        z = multiply(z, z, p)
        n //= 2
    return answer


def anchors(n, p, L, T, M, V):
    lam = (B_COEFF-A_COEFF)*pow(B_COEFF+A_COEFF, -1, p) % p
    plus = (L*T-n*M*V*lam) % p
    km = lam if n % 2 == 0 else pow(lam, -1, p)
    minus = (n*M*V*km-L*T) % p
    return plus, minus


def prime_table(data, p):
    assert is_prime(p) and p % 4 == 3
    L, T, M, V = (data[key] % p for key in ("L", "T", "M", "V"))
    row = {"prime": p, "inert": True, "actual_anchor_residues": [L, T, M, V],
           "sigma_mod_p": data["sigma"] % p, "Omega_mod_p": data["Omega"] % p,
           "coefficient_determinant_mod_p": (B_COEFF*B_COEFF-A_COEFF*A_COEFF) % p}
    if row["coefficient_determinant_mod_p"] == 0:
        row.update({"usable": False, "reason": "Möbius map has bad reduction: b^2-a^2=0 mod p"})
        return row
    assert row["sigma_mod_p"] and row["Omega_mod_p"]
    row["usable"] = True
    point_data = []
    seen = set()
    for x in range(p+1):
        theta = phase(x, p)
        assert (theta[0]**2+theta[1]**2) % p == 1
        seen.add(theta)
        if x not in (0, p):
            point_data.append((x, theta, (theta[0]*L-theta[1]*T) % p))
    assert len(seen) == p+1
    constant = 52*data["A"] % p
    assert constant == (M*M-L*L) % p
    roots = [[] for _ in range(p+1)]
    residual_values = [[] for _ in range(p+1)]
    for x, theta, negative_L in point_data:
        value = (1, 0)
        for r in range(p+1):
            phi = scalar_image(value, p)
            positive_M = (phi[0]*M-phi[1]*V) % p
            residual = (positive_M*positive_M-negative_L*negative_L-constant) % p
            residual_values[r].append(residual)
            if residual == 0:
                roots[r].append(x)
            value = multiply(value, theta, p)
        assert value == (1, 0)
    good = [r for r, rroots in enumerate(roots) if not rroots]
    row.update({"nonanchor_group_order": p+1,
                "nonanchor_source_halfangles": "1,...,p-1; 0 and infinity are the two removed source anchors",
                "root_free_exponent_residues_mod_p_plus_1": good,
                "root_counts_by_exponent_residue": [len(z) for z in roots],
                "first_root_halfangle_by_exponent_residue": [z[0] if z else None for z in roots],
                "full_residual_table_sha256": sha256(json.dumps(residual_values,separators=(",", ":")).encode()).hexdigest(),
                "anchor_lambda_mod_p": (B_COEFF-A_COEFF)*pow(B_COEFF+A_COEFF, -1, p) % p,
                "anchor_test": "LT-n*MV*lambda and n*MV*(lambda if n even else lambda^-1)-LT must both be nonzero",
                "complete_zero_status_period": p*(p+1)})
    return row


def certificate_for(data, n, p):
    """An independently binary-powered full certificate at one signed exponent."""
    L, T, M, V = (data[key] % p for key in ("L", "T", "M", "V"))
    plus, minus = anchors(n, p, L, T, M, V)
    values = [plus]
    residuals = []
    for x in range(1, p):
        theta = phase(x, p)
        phi = scalar_image(direct_power(theta, n, p), p)
        negative_L = (theta[0]*L-theta[1]*T) % p
        positive_M = (phi[0]*M-phi[1]*V) % p
        residual = (positive_M*positive_M-negative_L*negative_L-52*data["A"]) % p
        residuals.append(residual)
        values.append(residual*pow(4*x, -1, p) % p)
    values.append(minus)
    return {"signed_exponent": n, "prime": p,
            "normalized_quotient_values_halfangles_0_through_p_minus_1_then_infinity": values,
            "all_nonzero": all(values), "anchor_values": [plus, minus],
            "nonanchor_original_residuals": residuals,
            "source_power_evaluation": "separate binary exponentiation, including conjugation for negative n"}


def terminal_height_patch(data, n):
    """Close a forced small phase denominator, without any norm-divisor scan."""
    assert n == -48271
    Omega0 = base.exact(data["Omega"], 136)
    limit = 2103**2*Omega0
    assert 8**abs(n) <= limit < 9**abs(n)
    assert 5**63066 <= limit < 5**63067
    L, T = data["L"], data["T"]
    unit_L = [L, -L, -T, T]
    assert all(not data["L0"] <= value <= data["L1"] for value in unit_L)
    inert_small_controls = {}
    for p in (3, 7):
        pairs = [(a,b) for a in range(p) for b in range(p) if (a*a+b*b) % p == 0]
        assert pairs == [(0,0)]
        inert_small_controls[str(p)] = pairs
    phases = [(3,4),(3,-4),(-3,4),(-3,-4),(4,3),(4,-3),(-4,3),(-4,-3)]
    assert set(phases) == {(a,b) for a in range(-5,6) for b in range(-5,6)
                          if a*a+b*b == 25 and a*b != 0}
    rows = []
    for X,Y in phases:
        LN, TN = X*L-Y*T, X*T+Y*L
        in_L = 5*data["L0"] <= LN <= 5*data["L1"]
        in_t = (TN > 0 and TN*data["t0"] >= 5*(data["t0"]**2-13*data["S"])
                and TN*data["t1"] <= 5*(data["t1"]**2-13*data["S"]))
        integral = LN % 5 == TN % 5 == 0
        assert not (in_L and integral)
        rows.append({"primitive_phase": [X,Y,5],
                     "negative_L_numerator_mod5": LN % 5,
                     "negative_T_numerator_mod5": TN % 5,
                     "negative_circle_coordinates_integral": integral,
                     "inside_original_L_window": in_L,
                     "inside_original_literal_t_trace_window": in_t,
                     "mother_possible": False})
    in_window = [row for row in rows if row["inside_original_L_window"]]
    assert len(in_window) == 1 and in_window[0]["primitive_phase"] == [3,-4,5]
    assert not in_window[0]["negative_circle_coordinates_integral"]
    assert in_window[0]["inside_original_literal_t_trace_window"]
    return {"signed_exponent": n,
            "height_limit": base.summary(limit),
            "power_8": base.summary(8**abs(n)), "power_9": base.summary(9**abs(n)),
            "exact_inequality": "8^48271 <= 2103^2*Omega0 < 9^48271",
            "forced_primitive_phase_denominator": "h<=8, h odd; h=3,7 impossible; units already outside original L window; only h=5 remains",
            "small_inert_norm_zero_pairs": inert_small_controls,
            "four_unit_sources_outside_original_L_window": True,
            "all_eight_denominator5_phases": rows,
            "result": "No original integer negative-circle source survives, regardless of coupling or stock tests downstream.",
            "not_a_factor_scan": "These eight phases follow from the proved universal h<9 bound, without asking for any divisor of C,R,Omega,A,S,F,G,H,N."}


def verify(inputs, output):
    started = datetime.now(timezone.utc).isoformat()
    wall, cpu = perf_counter(), process_time()
    data = base.load_inputs(inputs)
    positive = list(range(1, MAX_ABS_EXPONENT+1))
    negative = list(range(-MAX_ABS_EXPONENT, 0))
    exponents = negative+positive
    assignment = {}
    tables = []
    cumulative = []
    for p in PANEL:
        row = prime_table(data, p)
        tables.append(row)
        if not row["usable"]:
            continue
        good = set(row["root_free_exponent_residues_mod_p_plus_1"])
        L, T, M, V = row["actual_anchor_residues"]
        accepted, newly = [], []
        for n in exponents:
            if n % (p+1) in good and all(anchors(n, p, L, T, M, V)):
                accepted.append(n)
                if n not in assignment:
                    assignment[n] = p
                    newly.append(n)
        row["covered_positive_count"] = sum(n > 0 for n in accepted)
        row["covered_negative_count"] = sum(n < 0 for n in accepted)
        row["newly_covered_positive_count"] = sum(n > 0 for n in newly)
        row["newly_covered_negative_count"] = sum(n < 0 for n in newly)
        row["signed_accepted_exponents_sha256"] = sha256(json.dumps(accepted,separators=(",", ":")).encode()).hexdigest()
        cumulative.append({"prime": p, "covered_count": len(assignment),
                           "remaining_count": len(exponents)-len(assignment)})
    remaining_positive = [n for n in positive if n not in assignment]
    remaining_negative = [n for n in negative if n not in assignment]
    assert remaining_positive == [] and remaining_negative == [-48271]
    terminal = terminal_height_patch(data, remaining_negative[0])
    signed_remaining = remaining_negative+remaining_positive
    remaining = {"range": "1<=abs(n)<=63066", "positive": remaining_positive,
                 "negative_signed": remaining_negative,
                 "total": len(signed_remaining),
                 "positive_count": len(remaining_positive), "negative_count": len(remaining_negative),
                 "not_a_solution_claim": True,
                 "meaning": "No listed good-reduction prime gave the complete one-sided certificate."}
    controls = {}
    for n in (1, -1, 2, -2, 66, -66, 134, -134, 63066, -63066):
        chosen = assignment.get(n)
        if chosen is None:
            controls[str(n)] = {"covered": False, "usable_prime_failures": {
                str(row["prime"]): {
                    "first_nonanchor_root_halfangle": row["first_root_halfangle_by_exponent_residue"][n % (row["prime"]+1)],
                    "anchor_values": list(anchors(n, row["prime"], *row["actual_anchor_residues"]))}
                for row in tables if row["usable"]}}
        else:
            control = certificate_for(data, n, chosen)
            assert control["all_nonzero"]
            controls[str(n)] = {"covered": True, "certificate": control}
    residual_class_counts = {"positive_mod66": {str(r):sum(n % 66 == r for n in remaining_positive) for r in range(66)},
                             "negative_mod66": {str(r):sum(n % 66 == r for n in remaining_negative) for r in range(66)}}
    canonical_assignment = [[n, assignment[n]] for n in exponents if n in assignment]
    (output/"remaining_exponents.json").write_text(json.dumps(remaining,indent=2)+"\n")
    (output/"first_prime_assignment.json").write_text(json.dumps(canonical_assignment,separators=(",", ":"))+"\n")
    receipt = {"status": "PASS", "started_utc": started,
               "frozen_receiver_D": 13, "full_U": base.summary(data["U"]),
               "receiver_short_tag": data["U"] % 2**32,
               "fixed_parameter": [A_COEFF, B_COEFF], "max_abs_exponent": MAX_ABS_EXPONENT,
               "requested_fixed_panel": PANEL,
               "usable_primes": [r["prime"] for r in tables if r["usable"]],
               "bad_reduction_primes": [r["prime"] for r in tables if not r["usable"]],
               "total_signed_exponents": len(exponents),
               "covered_signed_exponents": len(assignment),
               "covered_positive_count": MAX_ABS_EXPONENT-len(remaining_positive),
               "covered_negative_count": MAX_ABS_EXPONENT-len(remaining_negative),
               "remaining_total": len(signed_remaining),
               "remaining_positive_count": len(remaining_positive),
               "remaining_negative_count": len(remaining_negative),
               "remaining_positive_first_50": remaining_positive[:50],
               "remaining_negative_nearest_zero_50": remaining_negative[-50:],
               "remaining_classes": residual_class_counts,
               "prime_tables": tables, "coverage_after_each_usable_prime": cumulative,
               "selected_actual_certificates_and_failure_controls": controls,
               "terminal_height_patch": terminal,
               "combined_all_nonzero_integer_exponent_theorem": {
                   "status": "PROVED",
                   "parameter": "c=1103/1000",
                   "finite_panel_covered_signed_exponents": len(assignment),
                   "height_patch_covered_signed_exponents": [-48271],
                   "growth_tail": "all |n|>=63067",
                   "conclusion": "For every integer n!=0 and every rational norm-one theta, Z=theta*Z_star and W=F_c(theta^n)*W_star have no original mother-axis lift in either stock branch.",
                   "scope_limit": "At the exceptional exponent and the growth tail, only mother impossibility is proved; nonanchor rational coupling roots are not asserted absent."},
               "assignment_sha256": sha256(json.dumps(canonical_assignment,separators=(",", ":")).encode()).hexdigest(),
               "remaining_sha256": sha256(json.dumps(signed_remaining,separators=(",", ":")).encode()).hexdigest(),
               "proof_scope": "Each covered signed exponent excludes every nonanchor rational coupling source for the fixed graph; anchors fail the original mother domain. Uncovered exponents are undecided by this fixed panel.",
               "growth_tail_used": "All |n|>=63067 already fail original mother by the independent denominator-growth theorem; not counted as finite panel coverage.",
               "original_mother_predicate_preserved": "Full U, D=13, four integer roots, both true physical endpoint pairs, J=f34 or f36, and exact ek=N are unchanged.",
               "no_unknown_norm_factor_or_divisor_scan": True,
               "no_dynamic_panel_expansion": True,
               "wall_seconds": perf_counter()-wall, "cpu_seconds": process_time()-cpu}
    (output/"coverage_receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
    return {key: receipt[key] for key in (
        "status", "total_signed_exponents", "covered_signed_exponents", "covered_positive_count",
        "covered_negative_count", "remaining_total", "remaining_positive_count", "remaining_negative_count",
        "bad_reduction_primes", "remaining_positive_first_50", "remaining_negative_nearest_zero_50",
        "wall_seconds", "cpu_seconds")}


def main():
    parser = ArgumentParser()
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True,exist_ok=True)
    print(json.dumps(verify(args.inputs,args.output_dir),indent=2))


if __name__ == "__main__":
    main()
