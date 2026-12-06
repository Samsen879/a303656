"""Audit the complete q=13 continuation and the earlier analytic headroom."""

from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from sys import argv,path

PIN="9b98464350805057e9579f351a47d54fc69138ecd5a71adfb0f89a4422595ef3"


def audit(workspace):
    root=workspace/"a303656-balanced-signed-prefix"
    raw=(root/"SHA256SUMS.txt").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    for line in raw.decode().splitlines():
        checksum,name=line.split("  ")
        assert sha256((root/name).read_bytes()).hexdigest()==checksum,name
    path.insert(0,str(root))
    from verify_balanced import audit as predecessor
    predecessor(workspace)


def analytic_controls():
    from block_tail import analytic_bound
    from pair_budget import conductor_cap

    for lo,want,largest in ((4096,49,93),(8192,54,339)):
        cap,marks=conductor_cap(2*lo-1)
        assert cap==want
        first,repeat,completion,other=analytic_bound(lo,2*lo-1,cap)
        assert first<F(1,2**80) and repeat<F(1,2**80)
        assert max(first,repeat,other)<completion
        assert completion+other<F(1,2**largest)<F(1,2**80)
        print(f"B in [{lo},{2*lo-1}]: conductor cap 2^{cap}, pair analytic sum below 2^-{largest}.")
        print(f"Exact primorial controls {marks}.")
    cap,_=conductor_cap(4095)
    assert cap==44
    first,repeat,completion,other=analytic_bound(2048,4095,cap)
    assert max(first,repeat,other)<F(1,2**80) and completion>2**24
    print("At B=2048 this finite-support completion majorant exceeds 2^24 using the literal polynomial factor.")


def physical_controls(weights,scores):
    from balanced_fibre import heights,signed_kernel
    from bit_onset_verify import floor_controls
    from block_tail import rankin_product
    from finite_arithmetic import integer_availability
    from first_geometry import geometry_constants,native_geometry_controls
    from pair_budget import native_controls

    floor_controls()
    native_geometry_controls(weights,geometry_constants(weights))
    native_controls()
    r=6643
    s,t=28,3**13+25
    assert (t-s)%r==0 and r>4096 and s%120==t%120==28
    assert (t-s).bit_length()==21
    assert signed_kernel((0,0,0),scores[0],(28,28),(28,28))<0
    u=heights((0,0,0),scores[0])[0]
    assert -signed_kernel((0,0,0),scores[0],(28,28),(28,28))<=u
    assert F(1,r)<rankin_product(21,1,1,3)/16
    X=F(t)+F(3,4)
    cuts=((0,X//1),(X//1,(2*X)//1))
    assert tuple((U-L,integer_availability(L,U,t)) for L,U in cuts)==((t,1),(t+1,t+1))
    print("Native far-divisor adverse sign and both literal availability denominators PASS.")


def verify_endpoint(workspace):
    from adaptive_input import interval
    from early_ledger import Ledger,first_geometry,repeat_charges
    from first_geometry import first_geometry_bound
    from repeat_uniform import repeat_cost

    ledger=Ledger(workspace)
    physical_controls(ledger.weights,ledger.scores)

    bridge=ledger.evaluate(16384,"carried")
    assert F("0.871549351650573942")<=bridge.support<F("0.871549351650573943")
    assert F("0.000031834352959909")<=bridge.margin<F("0.000031834352959910")
    assert first_geometry(16384,ledger.weights,ledger.geometry)==first_geometry_bound(
        16384,ledger.weights,ledger.geometry)[0]
    assert all(repeat_charges(16384,s)==sum(repeat_cost(14,s,log_floor=16384).values())
               for s in ledger.scores)

    start=8192
    carried=ledger.evaluate(start,"carried")
    split=ledger.evaluate(start)
    both=ledger.evaluate(start,direct_typed=True)
    assert carried.support_room<split.support_room<0<both.support_room
    assert carried.margin<0<split.margin==both.margin
    assert both.support>bridge.support
    assert split.cost[:2]==both.cost[:2]
    assert {k for k in split.cost[2] if split.cost[2][k]!=both.cost[2][k]}=={"prefix"}
    assert split.cost[2]["prefix"]>both.cost[2]["prefix"]
    for label,r in (("carried",carried),("typed split only",split),("both",both)):
        print(f"B={start} {label}: support {interval(r.support)}, room {interval(r.support_room)}, comparison {interval(r.margin)}.")
    for k,name in enumerate(("mixed signed","unweighted","direct weighted")):
        row_before=carried.cost[k]
        row_after=both.cost[k]
        print(f"{name} prefix {interval(row_before['prefix'])} -> {interval(row_after['prefix'])}.")
        print(f"{name} near+far {interval(row_before['near']+row_before['far'])} -> {interval(row_after['near']+row_after['far'])}.")
        print(f"{name} type cut exponents {[v[3:] for v in ledger.plan(start)[k].values()]}.")
    r=ledger.evaluate(16383,direct_typed=True)
    assert r.support>=both.support and r.margin>=both.margin
    print(f"B=16383: support {interval(r.support)}, comparison {interval(r.margin)}.")
    print(f"B=16384 pinned bridge: support {interval(bridge.support)}, comparison {interval(bridge.margin)}.")

    older=ledger.evaluate(4096)
    adverse=ledger.baseline[0]-older.cost[0]["prefix"]
    assert adverse<F("-0.00009900088")
    print("B=4096 signed room after retaining the prefix alone and granting zero other costs",interval(adverse))
    print("Both literal cuts pass throughout q=13 and at every later pinned scale.")
    print("For every real X >= 2^8192, strict finite comparison holds and support within class 8 exceeds 87.15493516%.")


def main():
    assert __debug__
    workspace=Path(argv[1]).resolve() if len(argv)>1 else Path(__file__).resolve().parents[1]
    audit(workspace)
    from block_tail import primitive_controls
    primitive_controls()
    analytic_controls()
    verify_endpoint(workspace)


if __name__=="__main__":
    main()
