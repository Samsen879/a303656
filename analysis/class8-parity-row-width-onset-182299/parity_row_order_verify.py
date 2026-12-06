"""Exact parity-order improvement with the pinned disjoint near term."""

from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from pathlib import Path

from arithmetic import lower_upper_mu
from bit_onset_verify import floor_controls, report
from disjoint_tail import disjoint_near, local_certificates, native_overlap_controls
from dyadic_support import q20_split
from endpoint_budget import TARGET, endpoint_budget
from first_digit_tail import near_certificate
from first_geometry import first_geometry_bound, geometry_constants
from parity_row_order import baseline_order, native_parity_controls, parity_order, parity_order_rows
from projected_prefix import projected_coefficients
from signed_endpoint import conditional_rows, drop_prefix_cost, first_difference_cap
from signed_endpoint_verify import geometry17
from verify import ledger_inputs, show


def audit_pins():
    root=Path(__file__).resolve().parent
    sources=root/"sources"
    manifest=(sources/"DISJOINT_SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest()=="23ac5827ce94379e868816408d25e7e7cf3ec68fbe9a4018f47394579f985898"
    renamed={"PROOF.md","ROOT_REPLAY.txt","SOURCES.md","endpoint_budget.py"}
    for line in manifest.decode().splitlines():
        digest,name=line.split("  ")
        path=sources/f"DISJOINT_{name}" if name in renamed else root/name
        assert sha256(path.read_bytes()).hexdigest()==digest,name


def main():
    assert __debug__
    audit_pins()
    geometry17()
    floor_controls()
    _,split=q20_split()
    inputs,limit=ledger_inputs(geometry_block=18,with_weighted_prefix=True)
    weights,scores,bases,rows,clocks=inputs
    clocks=projected_coefficients(clocks)
    geometry=geometry_constants(weights)
    signed=conditional_rows(scores[0])
    inputs=weights,scores,bases,rows,clocks
    direct=parity_order_rows(scores[2],rows[2])
    previous=baseline_order(rows[2])
    leading,min_floor_order=parity_order(2**17,direct)
    assert bases[2]==limit+sum(previous.values())
    saving=sum(previous.values())-sum(leading.values())
    uniform= saving-sum(min_floor_order.values())
    assert saving>uniform>0
    for key in leading:
        show(f"Old limiting weighted order {key}",previous[key])
        show(f"Parity limiting weighted order {key}",leading[key])
    show("Leading total weighted order saving",saving)
    show("Uniform weighted order saving over the inherited ledger",uniform)

    baseline=near_certificate(scores[2],rows[2])
    screens=local_certificates(scores[2],baseline)
    native_parity_controls(scores[2])
    native_overlap_controls(scores[2])
    print("Native weighted row widths, r=13 reallocation counterexample, true overlap and literal cuts PASS.",flush=True)

    @cache
    def evaluate(B, use_parity=True):
        drop=sum(drop_prefix_cost(B,scores[0],clocks,signed).values())
        diff=first_difference_cap(B,weights)
        first=first_geometry_bound(B,weights,geometry)[0]
        near=sum(disjoint_near(B,split[0],baseline,screens).values())
        if use_parity:
            finite=sum(parity_order(B,direct)[1].values())
            adapted=(weights,scores,(bases[0],bases[1],bases[2]-saving),rows,clocks)
        else:
            finite=None
            adapted=inputs
        return endpoint_budget(B,adapted,limit,split,drop_prefix=drop,first_difference=diff,
                               support_first=first,weighted_near=near,weighted_order=finite)

    old_f,old_p=evaluate(212281,False),evaluate(212282,False)
    assert F("-0.000000000004122466")<=old_f.slack<=F("-0.000000000004122465")
    assert F("0.000000000008424079")<=old_p.slack<=F("0.000000000008424080")
    before,passing=evaluate(182298),evaluate(182299)
    assert F("-0.000000000107071196")<=before.margin<=F("-0.000000000107071195")
    assert F("0.000000000065214903")<=passing.margin<=F("0.000000000065214904")
    assert before.slack>0 and passing.slack>0 and before.margin<0<passing.margin

    for B in (2**17,182298,182299,262144,524288,1048576):
        old,new=evaluate(B,False),evaluate(B)
        assert new.weighted_first==old.weighted_first and new.margin==old.margin
        assert all(new.weighted_charges[k]==old.weighted_charges[k]
                   for k in new.weighted_charges if k!="phasewise order")
        assert new.slack-old.slack>=uniform
        assert new.support>TARGET
        if B>=182299:
            assert new.support>F("0.897") and new.margin>0
        report(B,new)

    old=evaluate(182299,False)
    show("Old support room at comparison start",old.slack)
    show("New support room at comparison start",passing.slack)
    # For any inherited >86.8% certificate with numerator n<=n_upper,
    # the order saving raises the quotient above 1/(1/0.868-uniform/n_upper).
    mu_upper=lower_upper_mu()[1]
    n_upper=60*(F(7,480)*mu_upper)**2
    denom=1/TARGET-uniform/n_upper
    assert denom>0
    bridge=1/denom
    show("All later inherited 86.8% support certificates after the order saving",bridge)
    assert bridge>F("0.897")
    print("Adjacent joint threshold: fail=182298, pass=182299 (comparison).",flush=True)
    print("Both original cuts exceed 89.7% support and clear the finite comparison for every real X >= 2^182299.",flush=True)


if __name__=="__main__":
    main()
