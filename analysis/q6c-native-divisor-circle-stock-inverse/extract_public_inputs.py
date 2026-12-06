#!/usr/bin/env python3
"""Extract exactly three byte-pinned public fields from the original nested archive."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from sys import argv
from zipfile import ZipFile

root_hash="0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
chain=("D13_fixed_U_mixed_p2p3_low_complete.zip","D13_fixed_U_interpolated_phases.zip",
       "D13_fixed_U_mixed_and_phase49.zip","D13_fixed_U_residual_classes.zip",
       "D13_fixed_U_inverse_square_axis.zip","D13_fixed_U_signed_height_phase.zip",
       "D13_fixed_U_weighted_complement.zip","D13_fixed_U_192bit_order_factors.zip",
       "D13_fixed_U_primitive_divisor_gap.zip","D13_fixed_U_common_order_bridge.zip")
branches={
 "D13_fixed_U_linked_slopes_13adic.zip":{
  "axes.json":"9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
  "compact_stock.txt":"5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6"},
 "D13_fixed_U_shallow_top_complement.zip":{
  "bridge_case.json":"a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6"},
}
src=Path(argv[1]).read_bytes()
assert sha256(src).hexdigest()==root_hash
for name in chain:
    with ZipFile(BytesIO(src)) as z: src=z.read(name)
out=Path(argv[2])
out.mkdir(parents=True,exist_ok=True)
with ZipFile(BytesIO(src)) as outer:
    for branch,fields in branches.items():
        with ZipFile(BytesIO(outer.read(branch))) as inner:
            for name,pin in fields.items():
                payload=inner.read(name)
                assert sha256(payload).hexdigest()==pin
                (out/name).write_bytes(payload)
print("Three public frozen input fields match exact published-source digests.")
