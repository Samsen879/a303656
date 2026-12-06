#!/usr/bin/env python3
"""Frozen R9-06 A-sharp replay. Python standard library, with optional C++17."""
import argparse
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import importlib.util
import json
import os
from math import isqrt, prod
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
Z, E, C0 = 2**55, 71682264820174295, 49686359756255167
W = F(273, 1250)
SCALE = 10**18
TICKS = [1122620320, 36777963517, 1, 4082511372, 2095013304, 9055056791, 1]


def digest(data):
    return sha256(data).hexdigest()


def load_module(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def data(name):
    return json.loads((HERE / name).read_bytes())


def check_manifest():
    for line in (HERE / "SHA256SUMS.txt").read_text().splitlines():
        expected, name = line.split("  ", 1)
        assert Path(name).name == name and digest((HERE / name).read_bytes()) == expected, name


def clock_gate():
    gate = load_module("verify_complete_gate")
    modulus = load_module("qbar_check").qbar()
    order = gate.check_order_inputs()
    gate.coefficient_audit()
    point = gate.frozen_point()
    low2, high2 = gate.ln2_enclosure()
    assert (E - 1)*high2 < C0 < E*low2
    assert point["C0"] == C0 and point["binary_exponent_E"] == E
    assert point["qbar"] == modulus["qbar"]
    assert point["clean_gate_margin"] == "111/250"
    sieve = bytearray(b"\1") * 35802
    for p in range(2, isqrt(35801) + 1):
        if sieve[p]:
            for j in range(p*p, 35802, p):
                sieve[j] = 0
    period = 680*216*prod(p for p in range(7, 35802, 4) if sieve[p])
    assert (2*period).bit_length() == 25820 and period < 2**26000
    c = F(99, 100)*C0
    assert c > F(Z, 2) and c > 110*high2 + 140 and c*c > 9*Z
    assert (F(91,100)*c-3)/(F(621,1000)*c) > F(35,24)
    assert F(3,5)*c > 10**10 and F(621,1000)/F(91,100) < F(137,200)
    for slope, log_upper in [(F(91,100), F(1098613,10**6)), (F(621,1000), F(1609438,10**6))]:
        assert c - log_upper*(slope*c + 4) > 2*high2
    assert F(2**64, 2**64-F(1,2)) < 1+F(1, SCALE)
    return {
        "C0": C0, "binary_exponent": E, "L": point["qbar"],
        "clean_gate_margin": point["clean_gate_margin"],
        "endpoint_log_margins_floor": point["six_log_margins_floor"],
        "log_h_over_sqrtZ_lower": order["new_log_h_over_sqrtZ_lower"],
        "Cstar": point["Cstar"], "t": point["t"],
        "H3": modulus["H3"], "H5": modulus["H5"],
    }


def head_aggregate():
    head = data("head_slices.json")
    scores, refunds = head["scores"], head["refunds"]
    assert len(scores) == len(refunds) == 216
    assert all(score*1000 > refund > 0 for score, refund in zip(scores, refunds))
    assert sum(scores) == 155940044968311763172
    assert sum(refunds) == 371429358573806366
    assert digest(json.dumps(refunds).encode()) == "14f6520bfdaa75c7c79b485efb45b1d37d5188edef1c62fc6e1b420c0a8c97f2"
    total = 1000*sum(scores) - sum(refunds)
    den = 7*19*31*11*71*216
    head_tick = -(-total // den)
    assert den == 695533608 and head_tick == 224201493278458
    assert head_tick*den - total == 452050830
    return head_tick


def marker():
    encoded = data("selector.json")
    values = encoded["values"]
    rows = [[values[i] for i in row] for row in encoded["rows"]]
    table = {"mean": encoded["mean"], "histories": [
        {"history": h, "marks": [rows[i] for i in idx]} for h, idx in encoded["histories"]
    ]}
    canonical = json.dumps(table, separators=(",", ":")).encode()
    assert digest(canonical) == encoded["canonical_sha256"]
    audit = load_module("independent_marker").run(table, C0)
    assert audit["fibers"] == 7200 and audit["histories"] == 180
    return audit


def histogram(cold):
    path = HERE / "histogram.json"
    if cold:
        with tempfile.TemporaryDirectory(prefix="cold-", dir=HERE) as tmp:
            binary = Path(tmp) / "histogram"
            generated = Path(tmp) / "histogram.json"
            subprocess.run(["g++", "-std=c++17", "-O2", str(HERE/"histogram.cpp"),
                            "-o", str(binary)], check=True, env=dict(os.environ, TMPDIR=tmp))
            subprocess.run([str(binary),str(generated)], check=True, stdout=subprocess.PIPE)
            result = json.loads(generated.read_bytes())
            del result["elapsed_seconds"]
            assert result == data(path.name)
    return path


def exact_ledger(hist, marks, head_tick):
    band_tool = load_module("independent_bands")
    export_tool = load_module("export_unmined")
    alloc_tool = load_module("allocation")
    sc = band_tool.sc
    old = band_tool.run(Z, E, W, hist, C0)
    unmined = export_tool.run(hist)
    par = sc.scalar(Z, E, W, C0)
    allocation = alloc_tool.allocation_check(data("allocation.json"), marks)
    assert F(allocation["Gamma3"]) < F(3,4) == F(allocation["Gamma5"])
    assert par["cs"] == F(967771,200000) and par["t"] == F(3328,2073795)
    assert par["depths"] == {5:23,17:13}
    assert pow(3,2,5) == 4 and pow(3,4,25) == 6
    assert pow(3,8,17) == pow(5,8,17) == 16
    assert pow(3,16,17**2) == 171 and pow(5,16,17**2) == 205
    tails = par["tails"]
    assert tails == list(map(F, old["tail_caps"])) == list(map(F, unmined["tail_caps"]))
    assert len(tails) == 63
    old_bounds = list(map(F, old["band_bounds"]))
    assert len(old_bounds) == 62
    assert F(unmined["terminal"]["old_full_band_bound"]) == old_bounds[-1]

    bounds, new_bands = [], []
    for i, row in enumerate(unmined["bands"]):
        assert row["index"] == i
        e3, e5 = F(row["E3"]), F(row["E5"])
        sharp = F(3,4)*(sc.root(e3)+sc.root(e5))**2
        assert sharp < F(3,2)*(e3+e5)
        frozen = alloc_tool.QOLD**2 * old_bounds[i]
        graph = alloc_tool.QNEW**2 * sharp
        bounds.append(min(frozen, graph))
        if graph < frozen:
            new_bands.append(i)
    bounds.append(alloc_tool.QOLD**2*old_bounds[-1])
    assert len(bounds) == 62 and new_bands == list(range(24))
    old_price, _ = sc.min_slope_dual(tails, old_bounds)
    centered_price, blocks = sc.min_slope_dual(tails, bounds)
    pool_lengths = [last-first+1 for first,last,_,_,_ in blocks]
    assert pool_lengths == [9] + [1]*53

    c, dt, wi = par["c"], par["test"], par["WI"]
    mean = F(6504068,6868085)
    mean_price = mean*(F(13,15)+sc.root(F(4,375)))*old_price
    transient5 = 2*mean*sc.root(F(2,75))*sc.root(dt)*sc.root(F(2,5)*wi)/(F(3,5)*c)
    transient17 = 2*sc.root(F(816553554993,10**15)*dt)*sc.root(F(47,1700)*wi)/(F(3,5)*c)
    fees = par["ledger"].copy()
    fees[5] = par["bridge"]*(mean_price+centered_price+transient5+transient17)
    ticks = [sc.upper_integer(fee*SCALE) for fee in fees]
    payment = sc.upper_integer(sum(fees)*SCALE)
    assert ticks == TICKS
    assert payment == 53133165302 and sum(ticks) == 53133165306
    cap = head_tick + payment + 2
    assert cap == 224254626443762
    assert E < F(2487,2500)*2**56 < F(7,30)*2**77
    assert 224201500981391 < cap < 224254633187828

    return {
        "seven_exact_upper_fees": list(map(str, fees)),
        "ticks": ticks, "payment": payment, "sum_of_row_ceilings": sum(ticks),
        "head": head_tick, "reserve_ticks": 2, "strict_cap": cap, "denominator": SCALE,
        "signed_channels_before_outer_bridge": list(map(str, [mean_price, centered_price, transient5, transient17])),
        "new_bands": new_bands, "band_count": len(bounds), "tail_count": len(tails),
        "terminal_kept": True, "centered_pool_lengths": pool_lengths,
        "retained_depths": par["depths"],
    }


def native_floors():
    q = 7*13*19
    def cycle(b, modulus):
        h = next(j for j in range(1, modulus) if pow(b,j,modulus)==1)
        return [pow(b,j,modulus) for j in range(h)]

    # Odd squarefree Gaussian counts from the exact local formula and CRT.
    nu = [prod(p+(-1)**((p-1)//2)*(p*int(n%p==0)-1) for p in (7,13,19)) for n in range(q)]
    labels = [3**u+5**v for u in range(10) for v in range(7)]
    assert labels.count(28) == 2
    orbit = Counter((s+t)%q for s in cycle(3,q) for t in cycle(5,q))
    phase = [s+t for s in cycle(9,133) for t in cycle(5**18,133)]
    FJ = WJH = F()
    for n in range(1,q,7):
        H = F(sum(count*nu[(n-s)%q] for s,count in orbit.items()),q*sum(orbit.values()))
        J = F(sum(nu[(n-s)%q] for s in labels),q*len(labels))
        S = F(133*sum((n-s)%7!=0 and (n-s)%19!=0 for s in phase),108*len(phase))
        FJ += J*(1-S)/q
        WJH += J*H/q
    assert FJ == F(-73861,3016440) and WJH == F(1848918961,12489569820)

    controls = []
    for x in [F(250005499,1000), F(500011,2)]:
        for base, length in [(3,10),(5,7)]:
            assert (4*base**(length-1))**100 <= x**99 < (4*base**length)**100
        den = (2*x).__floor__()-x.__floor__()
        assert all((2*x-s).__floor__()-(x-s).__floor__()==den for s in labels)
        delta = x/den-1
        assert abs(delta)<=F(1,2*den)
        controls.append([str(x),den,str(-2*delta*(FJ+WJH))])
    assert F(controls[0][2]) < 0 < F(controls[1][2])
    assert [row[1] for row in controls] == [250005,250006]
    def r2(n):
        squares = {j*j:j for j in range(isqrt(n)+1)}
        return sum((1 if j==0 else 2)*(1 if n-j*j==0 else 2)
                   for j in squares.values() if n-j*j in squares)

    assert sum(r2(500011-s) for s in labels) == 184
    return controls


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--cold", action="store_true")
    args = parser.parse_args()
    check_manifest()
    clock = clock_gate()
    result = exact_ledger(histogram(args.cold), marker(), head_aggregate())
    norms = native_floors()
    if args.details:
        print(json.dumps({"clock":clock,"ledger":result,"native_floor_controls":norms}, indent=2))
    else:
        print("PASS A-sharp", "cold histogram" if args.cold else "bundled histogram")
        print("onset", E, "C0", C0, "gate margin", clock["clean_gate_margin"])
        print("selector boxes 7200 | bands 62 | tails 63 | graph bands 0..23 | terminal kept")
        print("seven outward ceilings", *result["ticks"])
        print("single ceiling", result["payment"], "| separate reserve", result["reserve_ticks"])
        print("strict cap", str(result["strict_cap"])+"/"+str(SCALE))
        print("native signed floor branches", norms[0][1], norms[1][1], "with opposite corrections")


if __name__ == "__main__":
    main()
