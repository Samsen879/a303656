"""Replay the signed-only replacement and compare it with the exact pinned ledger."""

from contextlib import redirect_stdout
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from io import StringIO
from pathlib import Path
from sys import argv,path
import re

PINS = {
    "a303656-deviation-fibre-prefix":
        "c716563d88749f2eb944cf20b0d5bd2e3074aec7873739f25273e54a8dfb2aeb",
    "a303656-joint-pair-budget":
        "f163e63a562686ee995824b264acbe326983791db0838a79549df62b67385ea1",
}


def audit(workspace):
    for name,pin in PINS.items():
        root=workspace/name
        raw=(root/"SHA256SUMS.txt").read_bytes()
        assert sha256(raw).hexdigest()==pin
        for line in raw.decode().splitlines():
            digest,filename=line.split("  ")
            assert sha256((root/filename).read_bytes()).hexdigest()==digest,(name,filename)
    path[:0]=[str(workspace/name) for name in PINS]
    from verify_joint import PINNED,verify_pins
    verify_pins(workspace)
    path[:0]=[str(workspace/name) for name in PINNED]
    print("Positive prefix, joint pair budget and underlying source manifests verified.")


def main():
    assert __debug__
    workspace=Path(argv[1]).resolve() if len(argv)>1 else Path(__file__).resolve().parents[1]
    audit(workspace)
    from adaptive_input import interval
    from balanced_fibre import coefficient_table,native_controls
    from bit_onset_verify import floor_controls
    from common_order import tail_block_rows
    from deviation_fibre import coefficient_table as positive_coefficients
    from dyadic_support import q20_split
    from endpoint_budget import TARGET,endpoint_budget
    from first_geometry import first_geometry_bound,geometry_constants
    from parity_row_order import baseline_order,parity_order,parity_order_rows
    from phase_bounds import first_cost,prefix_charge,tail_cost
    from projected_prefix import projected_coefficients
    from repeat_uniform import TINY,repeat_cost
    from signed_endpoint import conditional_rows,drop_prefix_cost,first_difference_cap,score_extrema
    from symmetric_linear_compare import mixed_linear_replacement
    from verify import ledger_inputs

    floor_controls()
    _,split=q20_split()
    cutoff,far_cap=split
    with redirect_stdout(StringIO()):
        inp,limit=ledger_inputs(geometry_block=18,with_weighted_prefix=True)
    weights,scores,bases,pinned,clocks=inp
    drop_score,plain_score,_=scores
    clocks=projected_coefficients(clocks)
    row_caps=conditional_rows(drop_score)
    geometry=geometry_constants(weights)
    _,_,r1,_=mixed_linear_replacement(drop_score,clocks[1])
    shared_log=(workspace/"a303656-shared-residual"/"ROOT_REPLAY.txt").read_text()
    match=re.search(r"Shared exponent residue modulo 120 r>1 linear upper coefficient "
                    r"\[[^,]+, ([^]]+)\]",shared_log)
    shared=F(match[1])
    assert shared==F("0.000018649700450624")
    parity=tuple(parity_order_rows(s,r) for s,r in zip(scores,pinned))
    marked=tuple(tail_block_rows(s,r)[1] for s,r in zip(scores[:2],pinned[:2]))
    chosen=(*marked,parity[2])
    shift=tuple(sum(baseline_order(old).values())-sum(parity_order(32768,new)[0].values())
                for old,new in zip(pinned,chosen))
    D,Z,V=bases
    adjusted=(D+shift[0],Z-shift[1],V-shift[2])
    adapted=weights,scores,adjusted,pinned,clocks

    absolute,balanced,bounds=coefficient_table(drop_score)
    native_controls(weights,drop_score,bounds)
    previous=tuple(2*max(score_extrema(drop_score))*a for a in clocks[2])
    assert all(0<d<=a<o for o,a,d in zip(previous,absolute,balanced))
    assert any(d<a for a,d in zip(absolute,balanced))
    for degree,(o,a,d) in enumerate(zip(previous,absolute,balanced),2):
        print(f"Degree {degree}: previous {interval(o)}, typed absolute {interval(a)}, balanced {interval(d)}.")

    positive_new=positive_coefficients()[0]
    positive_max=2*max(weights)**2

    @cache
    def replay(B):
        assert 16384<=B<=24976
        q=B.bit_length()-1
        raw=drop_prefix_cost(B,drop_score,clocks,row_caps)
        raw["signed raw linear"]=(r1+shared)/B
        higher=raw["projected raw higher"]
        assert higher==sum(c/B**k for k,c in enumerate(previous,2))
        finite=tuple(sum(parity_order(B,r)[1].values()) for r in chosen)
        first=first_geometry_bound(B,weights,geometry)[0]
        discount=first_difference_cap(B,weights)
        opts=dict(first_difference=discount,support_first=first,weighted_order=finite[2],
                  comparison_order=finite[:2])
        before=endpoint_budget(B,adapted,limit,split,drop_prefix=sum(raw.values()),**opts)
        new_higher=sum(c/B**k for k,c in enumerate(balanced,2))
        after=endpoint_budget(B,adapted,limit,split,drop_prefix=sum(raw.values())-higher+new_higher,**opts)
        assert after.weighted_charges==before.weighted_charges and after.support==before.support
        assert after.margin==before.margin+higher-new_higher

        # Previously certified positive direct prefix, independently of the signed branch.
        positive_gain=(1+F(5,B))**2*positive_max*sum(
            (a-b)/B**k for k,(a,b) in enumerate(zip(clocks[2],positive_new),2))
        numerator=60*before.weighted_first**2/(1+F(1,2**40))
        support=numerator/(numerator/before.support-positive_gain)

        if B==16384:
            def separate(S,row,k):
                return {
                    "physical repeat":sum(repeat_cost(q,S,log_floor=B).values()),
                    "common order":finite[k],
                    "typed harmonic":sum(tail_cost(q,row,cutoff,log_floor=B)[2].values()),
                    "far reciprocal":F(3,4)*max(abs(a) for line in S for a in line)*far_cap,
                    "analytic":TINY,
                }
            charges=raw|separate(drop_score,pinned[0],0)
            z_hi=adjusted[1]+prefix_charge(q,plain_score,clocks,log_floor=B) \
                +sum(separate(plain_score,pinned[1],1).values())
            _,m0_lo,m0_hi,_,_=first_cost(q,(F(1),)*8,log_floor=B)
            _,m_v,_,_,_=first_cost(q,weights,log_floor=B)
            ratio=max(m_v/m0_hi,1-discount/m0_lo)
            charges["first-ratio penalty"]=z_hi*max(F(0),1-ratio**2)
            assert adjusted[0]-sum(charges.values())==before.margin
            floor_higher=sum(c/17668**k for k,c in enumerate(previous,2))
            assert floor_higher>max(v for k,v in charges.items() if k!="projected raw higher")
            for name,v in charges.items():
                print(f"B={B} old signed {name} {interval(v)}.")
            print("Typed absolute higher-prefix ablation",
                  interval(sum(c/B**k for k,c in enumerate(absolute,2))))
            print("New balanced higher-prefix charge",interval(new_higher))
        return before.margin,after.margin,support

    fail,pass0=replay(17667)[0],replay(17668)[0]
    assert F("-0.000000008140739665")<=fail<=F("-0.000000008140739664")
    assert F("0.000000000229812579")<=pass0<=F("0.000000000229812580")
    old,new,support=replay(16384)
    assert F("-0.000012690241353022")<=old<=F("-0.000012690241353021")
    assert new>0 and F("0.871549351650573942")<=support<F("0.871549351650573943")
    assert support>TARGET
    for B in (16384,17667,17668,21246,24976):
        before,after,direct=replay(B)
        assert after>0 and direct>TARGET
        print(f"B={B}: old comparison {interval(before)}, new {interval(after)}, retained support {interval(direct)}.")
    print("Both original cuts pass support and strict finite comparison for every real X >= 2^16384.")
    print("B=16384 is the start of the priced block. All later pinned support floors are retained.")


if __name__=="__main__":
    main()
