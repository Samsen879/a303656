"""Replay the complete-signature near split and adjacent two-cut onset."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from pathlib import Path

from bit_onset_verify import floor_controls, report
from disjoint_tail import disjoint_near, local_certificates, mass_controls, native_overlap_controls
from dyadic_support import q20_split
from endpoint_budget import TARGET, endpoint_budget, first_passing_bit_length
from first_digit_tail import near_certificate, native_checks
from first_geometry import first_geometry_bound, geometry_constants
from optional_tail import split_near
from projected_prefix import projected_coefficients
from rankin_bound import short_split
from signed_endpoint import conditional_rows, drop_prefix_cost, first_difference_cap
from signed_endpoint_verify import geometry17
from verify import ledger_inputs, show


def audit_pins():
    root = Path(__file__).resolve().parent
    sources = root / "sources"
    manifest = (sources / "OPTIONAL13_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest() == "be2f2f0a4c1e8956616aea52c69fe9da9023fb2e6e011e233b83e6eac21617f7"
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ")
        path = sources / f"OPTIONAL13_{name}" if name in {"PROOF.md", "ROOT_REPLAY.txt", "SOURCES.md"} else root/name
        assert sha256(path.read_bytes()).hexdigest() == digest, name


def main():
    assert __debug__
    audit_pins()
    geometry17()
    floor_controls()
    _, split=q20_split()
    naive, union=mass_controls()
    show("Sum of individual optional reciprocal densities relative to a type",naive)
    show("Union optional reciprocal density relative to a type",union)
    show("Excess density if intersections were paid repeatedly",naive-union)
    inputs,limiting=ledger_inputs(geometry_block=18,with_weighted_prefix=True)
    weights,scores,bases,rows,clocks=inputs
    clocks=projected_coefficients(clocks)
    inputs=weights,scores,bases,rows,clocks
    geometry=geometry_constants(weights)
    signed=conditional_rows(scores[0])
    baseline=near_certificate(scores[2],rows[2])
    native_checks(scores[2],baseline)
    native_overlap_controls(scores[2])
    print("Disjoint reciprocal controls, conflicting native lifted clocks, all-four native pair and literal cuts PASS.",flush=True)
    screens=local_certificates(scores[2],baseline)

    @cache
    def evaluate(B, mode="joined"):
        drop=sum(drop_prefix_cost(B,scores[0],clocks,signed).values())
        first=first_geometry_bound(B,weights,geometry)[0]
        diff=first_difference_cap(B,weights)
        if mode=="mod13":
            near=split_near(B,split[0],baseline,screens[(13,)])
        else:
            near=disjoint_near(B,split[0],baseline,screens,use_joins=mode=="joined")
        return endpoint_budget(B,inputs,limiting,split,drop_prefix=drop,first_difference=diff,
                               support_first=first,weighted_near=sum(near.values()))

    old_fail,old_pass=evaluate(227625,"mod13"),evaluate(227626,"mod13")
    assert F("-0.000000000002520950")<=old_fail.slack<=F("-0.000000000002520949")
    assert F("0.000000000009110544")<=old_pass.slack<=F("0.000000000009110545")
    fail,start=first_passing_bit_length(evaluate,182299,227626)
    assert (fail,start)==(212281,212282)
    assert F("-0.000000000004122466")<=evaluate(fail).slack<=F("-0.000000000004122465")
    assert F("0.000000000008424079")<=evaluate(start).slack<=F("0.000000000008424080")
    assert F("0.000004432800931651")<=evaluate(start).margin<=F("0.000004432800931652")
    assert start<227626 and evaluate(fail).slack<0<evaluate(start).slack
    assert evaluate(fail).margin>0 and evaluate(start).margin>0
    print(f"Adjacent joint threshold: fail={fail}, pass={start}.",flush=True)
    for B in (fail,start,262144,524288,1048576):
        old,new=evaluate(B,"mod13"),evaluate(B)
        assert old.weighted_first==new.weighted_first and old.margin==new.margin
        assert all(old.weighted_charges[k]==new.weighted_charges[k] for k in old.weighted_charges if k!="typed harmonic")
        assert new.weighted_charges["typed harmonic"]<=old.weighted_charges["typed harmonic"]
        if B>=start:
            assert new.support>TARGET and new.margin>0
        report(B,new)
    B=182299
    old,singles,joined=(evaluate(B,mode) for mode in ("mod13","singles","joined"))
    show("Comparator-start old support room",old.slack)
    show("Comparator-start disjoint singleton support room",singles.slack)
    show("Comparator-start disjoint joined support room",joined.slack)
    show("Comparator-start weighted near saving",joined.slack-old.slack)
    show("Comparator-start extra saving from true pair projections",joined.slack-singles.slack)
    assert F("-0.000000441300212069")<=joined.slack<=F("-0.000000441300212068")
    assert F("0.000000223377271800")<=joined.slack-old.slack<=F("0.000000223377271801")
    assert F("0.000000005467686325")<=joined.slack-singles.slack<=F("0.000000005467686326")
    assert old.slack<singles.slack<joined.slack<0
    show("Old mod-13 near at the new passing integer",evaluate(start,"mod13").weighted_charges["typed harmonic"])
    show("Old mod-13 room at the new passing integer",evaluate(start,"mod13").slack)
    bridge=endpoint_budget(2**21,inputs,limiting,short_split())
    assert bridge.support>TARGET and bridge.margin>0
    print(f"Both original cuts jointly clear 86.8% and finite weighted improvement for every real X >= 2^{start}.",flush=True)


if __name__=="__main__":
    main()
