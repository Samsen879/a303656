"""Replay the direct prefix-only adjustment on the pinned original cuts."""

from contextlib import redirect_stdout
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from io import StringIO
from pathlib import Path
from sys import argv,path

JOINT_PIN = "f163e63a562686ee995824b264acbe326983791db0838a79549df62b67385ea1"


def load_baseline(workspace):
    joint = workspace/"a303656-joint-pair-budget"
    manifest = (joint/"SHA256SUMS.txt").read_bytes()
    assert sha256(manifest).hexdigest()==JOINT_PIN
    for line in manifest.decode().splitlines():
        digest,name = line.split("  ")
        assert sha256((joint/name).read_bytes()).hexdigest()==digest,name
    path.insert(0,str(joint))
    from verify_joint import PINNED,carried_evaluator,verify_pins
    verify_pins(workspace)
    path[:0] = [str(workspace/name) for name in PINNED]
    return carried_evaluator(workspace)


def main():
    assert __debug__
    workspace = Path(argv[1]).resolve() if len(argv)>1 else Path(__file__).resolve().parents[1]
    old = load_baseline(workspace)
    from adaptive_input import interval
    from bit_onset_verify import floor_controls
    from deviation_fibre import coefficient_table,controls
    from endpoint_budget import TARGET
    from frozen_input import frozen_score
    from phase_bounds import prefix_coefficients
    from projected_prefix import projected_coefficients

    floor_controls()
    with redirect_stdout(StringIO()):
        _,weights,_ = frozen_score()
    controls(weights)
    old_coefficients = projected_coefficients(prefix_coefficients())[2]
    new_coefficients,counts = coefficient_table()
    assert all(F(0)<b<a for a,b in zip(old_coefficients,new_coefficients))
    for degree,(a,b,count) in enumerate(zip(old_coefficients,new_coefficients,counts),2):
        print(f"Degree {degree}: old {interval(a)}, new {interval(b)}, strict divisor-subsets {count}.")

    maximum = 2*max(weights)**2
    differences = tuple(a-b for a,b in zip(old_coefficients,new_coefficients))

    @cache
    def evaluate(B,quartic_only=False):
        assert 16384<=B<=24976
        before = old(B)
        raw_gain = maximum * (differences[2]/B**4 if quartic_only else
                              sum(a/B**k for k,a in enumerate(differences,2)))
        gain = (1+F(5,B))**2 * raw_gain
        numerator = 60*before.weighted_first**2/(1+F(1,2**40))
        second = numerator/before.support-gain
        assert second>0 and before.weighted_charges["prefix"]>gain
        return numerator/second,before.slack+gain,before.margin,gain

    B=21246
    before=old(B)
    charges=before.weighted_charges
    assert charges["prefix"]>max(a for key,a in charges.items() if key!="prefix")
    for key,a in charges.items():
        print(f"Old direct {key} at B={B} {interval(a)}.")
    gain=evaluate(B)[3]
    print("New direct prefix at old support threshold",interval(charges["prefix"]-gain))

    assert evaluate(16384)[1]>0
    assert evaluate(17667)[1]>0 and evaluate(17667)[2]<0
    assert evaluate(17668)[1]>0 and evaluate(17668)[2]>0
    assert old(17668).slack<0<evaluate(17668,True)[1]
    bridge=old(24977).support
    assert TARGET<evaluate(16384)[0]<evaluate(17668)[0]<bridge
    print("Fourth-degree improvement alone clears direct support at B=17668.",
          interval(evaluate(17668,True)[1]))
    print("B: direct support / room at 86.8% / unchanged comparison / prefix saving")
    for B in (16384,17667,17668,21246,24976):
        s,room,m,gain=evaluate(B)
        print(f"{B}: {interval(s)} / {interval(room)} / {interval(m)} / {interval(gain)}")
    print("Both literal cuts pass the joint certificate from X=2^17668.")
    print("Direct support already passes from X=2^16384. The inherited later floors are retained.")


if __name__=="__main__":
    main()
