"""Replay the marked signed-only prefix replacement on a material earlier interval."""

from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from sys import argv,path

PIN="af925b53f95c586cb4929cf9bed5e570d5d8144caba5958a3fe6c4cbffe68fe7"


def audit(workspace):
    root=workspace/"a303656-earlier-block"
    manifest=(root/"SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest()==PIN
    for line in manifest.decode().splitlines():
        check,name=line.split("  ")
        assert sha256((root/name).read_bytes()).hexdigest()==check,name
    path.insert(0,str(root))
    from verify_earlier import audit as precursor,analytic_controls
    precursor(workspace)
    analytic_controls()
    print("Earlier block and all inherited manifests verified.")


def raw_limit(ledger):
    from parity_row_order import baseline_order,parity_order
    from phase_model import DIRECTED_SCALE,kernel_tables
    from ray_optimizer import negated,upper_margin
    from tail_reference import TAIL_ENVELOPES
    from transfer_input import CLASS

    old=sum(baseline_order(ledger.rows[0]).values())
    assert old==upper_margin(kernel_tables(CLASS),TAIL_ENVELOPES,
                             negated(ledger.scores[0]),DIRECTED_SCALE)
    new=sum(parity_order(32768,ledger.orders[0])[0].values())
    assert new>=0
    return ledger.baseline[0]+new


def main():
    assert __debug__
    workspace=Path(argv[1]).resolve() if len(argv)>1 else Path(__file__).resolve().parents[1]
    audit(workspace)
    from adaptive_input import interval
    from early_ledger import Ledger
    from joint_rows import directed_rows,minimal_lengths,native_controls,positive_boundary,signed_prefix

    obj=Ledger(workspace)
    score=obj.scores[0]
    native_controls(score)
    assert minimal_lengths(4096)==(2585,1765)
    print("Computing the two marked conditional row caps at minimum axis lengths 2585 and 1765.",
          flush=True)
    rows=directed_rows(score,4096)
    positive,negative,separate=rows
    pos,neg=max(positive.values()),max(negative.values())
    assert 0<pos<separate[0] and 0<neg<=separate[1]
    print("Positive row cap by summed mark",interval(pos))
    print("Positive row cap with per-divisor mark maximization",interval(separate[0]))
    print("Negative row cap by summed mark",interval(neg))
    print("Negative row cap with per-divisor mark maximization",interval(separate[1]))
    print("Joint positive boundary coefficients",*[interval(x) for x in positive_boundary(positive)])

    P0=raw_limit(obj)
    older=signed_prefix(4096,obj,rows,P0,joint=False)
    newer=signed_prefix(4096,obj,rows,P0)
    raw_plus=P0-older["signed raw linear"]-older["projected raw higher"]
    assert raw_plus>F("0.00005")
    print("Complete signed raw prefix",interval(P0))
    print("Finite signed raw lower at B=4096",interval(raw_plus))
    for k,v in older.items():
        print(f"B=4096 old {k} {interval(v)}.")
    for k,v in newer.items():
        print(f"B=4096 new {k} {interval(v)}.")

    def replace(B):
        original_pair=obj.evaluate(B,direct_typed=True)
        old=signed_prefix(B,obj,rows,P0,joint=False)
        new=signed_prefix(B,obj,rows,P0)
        assert sum(old.values())==original_pair.cost[0]["prefix"]
        return original_pair,original_pair.margin+sum(old.values())-sum(new.values())

    original,comparison=replace(4096)
    simple=(1+F(5,4096))**2*F(22,4096)*pos
    assert simple>=newer["joint positive boundary"]
    print("B=4096 boundary using one maximum instead of joint terminal phases",interval(simple))
    print("B=4096 old signed prefix",interval(sum(older.values())))
    print("B=4096 new signed prefix",interval(sum(newer.values())))
    assert original.margin<0 and original.support_room<0
    print(f"B=4096: old comparison {interval(original.margin)}, new {interval(comparison)}, direct {interval(original.support)}.")

    start=6144
    original,comparison_new=replace(start)
    end,comparison_end=replace(8191)
    assert original.margin<0<comparison_new<=comparison_end and original.support_room>0
    assert F("0.870417848028336806")<=original.support<F("0.870417848028336807")
    assert end.support>=original.support
    bridge=obj.evaluate(8192,direct_typed=True)
    assert bridge.margin>0 and bridge.support>original.support
    print(f"B={start}: old comparison {interval(original.margin)}, new {interval(comparison_new)}, direct {interval(original.support)}.")
    print(f"B=8191: new comparison {interval(comparison_end)}, direct {interval(end.support)}.")
    print(f"B=8192 carried bridge: comparison {interval(bridge.margin)}, direct {interval(bridge.support)}.")
    if comparison>0:
        print("The strict finite comparison alone now clears the entire q=12 block.")
    else:
        print("B=4096 remains comparison-limited under these directed bounds.")
    print("Direct support and all tail and unweighted charges are unchanged.")
    print("Both literal cuts clear the joint test from X=2^6144, preserving all stronger later floors.")


if __name__=="__main__":
    main()
