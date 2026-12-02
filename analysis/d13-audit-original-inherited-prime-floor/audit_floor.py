#!/usr/bin/env python3
"""Replay only the six archived inherited-floor GCD lanes."""
from argparse import ArgumentParser
from ast import Assign, Name, literal_eval, parse
from hashlib import sha256
from io import BytesIO
from math import gcd, prod
from pathlib import Path
import re
from zipfile import ZipFile

ROOT_PIN = "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
PRIOR_PIN = "23fa74d1fbd769266965e81273e39a674bb4ce269443011886af504e4cb57630"
ANCESTRY = (
    "D13_fixed_U_mixed_p2p3_low_complete.zip", "D13_fixed_U_interpolated_phases.zip",
    "D13_fixed_U_mixed_and_phase49.zip", "D13_fixed_U_residual_classes.zip",
    "D13_fixed_U_inverse_square_axis.zip", "D13_fixed_U_signed_height_phase.zip",
    "D13_fixed_U_weighted_complement.zip", "D13_fixed_U_192bit_order_factors.zip",
    "D13_fixed_U_primitive_divisor_gap.zip", "D13_fixed_U_common_order_bridge.zip",
    "D13_fixed_U_linked_slopes_13adic.zip",
)
WEIGHTED_ARCHIVE = "c34f5af38cbeb7c3d6b16611b2e3dbfeddf24e85b7a7d6a3876aecf41d784d2f"
WEIGHTED_CODE = "6c85418e365c51f0495db8b228ce25e04c4f4c77cd4390daf6deafaf4800ac59"
WEIGHTED_PROOF = "c74fdffe29017ba0c9922671073ad7078219b71617ff216c9c1ae9aba407b120"
COMPACT_STOCK = "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6"
MIXED_CODE = "233f99a625f591e7f742f6304b6245c0c87a4733733f77f13960cabc82f215b6"
FAST_CODE = "222bdef444a22abe71b5a67fe66525ec2acec32657e785be563871c4fae5d84d"
PRIOR_DIR = "D13-original-sign1-six-prime-floors"
LABELS = (29, 30, 31, 32, 33, 35)


def require(value, message):
    if not value:
        raise ValueError(message)


def pinned(data, digest, name):
    require(sha256(data).hexdigest() == digest, f"SHA-256 mismatch: {name}")
    return data


def read(blob, name):
    with ZipFile(BytesIO(blob)) as archive:
        require(archive.namelist().count(name) == 1, f"ambiguous member: {name}")
        return archive.read(name)


def top_literals(source):
    result = {}
    for node in parse(source).body:
        if not (isinstance(node, Assign) and len(node.targets) == 1 and
                isinstance(node.targets[0], Name)):
            continue
        try:
            result[node.targets[0].id] = literal_eval(node.value)
        except (ValueError, TypeError):
            pass
    return result


def prior_source(prior_path):
    source = Path(__file__).resolve().with_name("PRIOR-SOURCE.sha256")
    items = dict((name, digest) for digest, name in
                 (row.split() for row in source.read_text().splitlines()))
    prior_path = prior_path.resolve(strict=True)
    result = {}
    for name, digest in sorted(items.items()):
        require(not Path(name).is_absolute() and ".." not in Path(name).parts,
                f"invalid dependency path: {name}")
        result[name] = pinned((prior_path / name).read_bytes(), digest, name)
    return result


def load(archive_path, prior_path):
    ancestors = [pinned(archive_path.read_bytes(), ROOT_PIN, "mixed order caps")]
    for name in ANCESTRY:
        ancestors.append(read(ancestors[-1], name))
    weighted = pinned(ancestors[7], WEIGHTED_ARCHIVE, ANCESTRY[6])
    code = pinned(read(weighted, "verify_weighted_complement.py"), WEIGHTED_CODE, "weighted verifier")
    pinned(read(weighted, "PROOF.md"), WEIGHTED_PROOF, "weighted proof")
    old = top_literals(code)
    compact = literal_eval(pinned(read(ancestors[11], "compact_stock.txt"),
                                  COMPACT_STOCK, "compact stock").decode())
    mixed = pinned(read(ancestors[3], "verify_mixed_and_phase49.py"), MIXED_CODE, "mixed verifier")
    q = top_literals(mixed)["q"]
    p2, p3 = map(int, re.search(rb"^p2,p3=(\d+),(\d+)$",mixed,re.MULTILINE).groups())
    fast = pinned(read(ancestors[2], "verify_fast_phases.py"), FAST_CODE, "cutoff consumer")
    prior = prior_source(prior_path)
    route = prior["Upstream/RouteData.lean"].decode()
    reduced = {int(label): int(modulus,16)
               for label,modulus in re.findall(r"⟨(\d+), (0x[0-9a-f]+)⟩",route)}
    orders = dict(literal_eval(re.search(r"^def orders : .* := (\[.*\])$",route,re.MULTILINE)[1]))
    cut = prior["Upstream/NativeFactorRoute.lean"].decode()
    upper = int(re.search(r"^def upper : Nat := (\d+)$",cut,re.MULTILINE)[1])
    cutoff = upper//2**160
    require(cutoff == top_literals(fast)["cutoff"] == 4230241392, "inherited cutoff mismatch")
    floor = prior["FloorData.lean"].decode()
    require(int(re.search(r"^def inheritedFloor : Nat := (\d+)$",floor,re.MULTILINE)[1]) ==
            cutoff+1, "prior Lean inherited floor mismatch")
    require(tuple(orders) == tuple(reduced) == tuple(old["orders"]) == LABELS and
            orders == old["orders"], "native label or exact order mismatch")
    rows = {}
    for (label,order), expected in zip(orders.items(),old["expected"]):
        base, exponent = compact[label]
        original = int(base,16)**exponent
        stripped, remainder = divmod(original,prod(old["small"].get(label,())))
        require(remainder == 0 and stripped > 1, f"inexact archived removal at {label}")
        removed = gcd(stripped,q*p2*p3)
        require(stripped == reduced[label]*removed, f"current block does not divide old block {label}")
        rows[label] = (order,original,stripped,reduced[label],removed,expected)
    require(tuple(rows) == LABELS and len(old["expected"]) == len(rows), "incomplete lane table")
    return prior, cutoff, rows


def intprod(step, start, stop):
    if stop-start <= 32:
        return prod(1+step*j for j in range(start,stop))
    midpoint = (start+stop)//2
    return intprod(step,start,midpoint)*intprod(step,midpoint,stop)


def verify(cutoff, rows):
    for b,(step,_,old,current,removed,expected) in rows.items():
        stop = (cutoff-1)//step+1
        require(1+step <= cutoff < 1+step*stop and 1+step*(stop-1) <= cutoff,
                f"inexact endpoints for {b}")
        digest = sha256()
        residue, batches = 1,0
        for lo in range(1,stop,1024):
            end = min(stop,lo+1024)
            product = intprod(step,lo,end)
            d = gcd(product,old)
            require(d == 1, f"archived unit failure at {b} [{lo},{end})")
            digest.update(f"{lo}:{end}:{d}\n".encode())
            residue = residue*(product % current)%current
            batches += 1
        require((stop-1,batches,digest.hexdigest()) == expected,
                f"archived batch commitment mismatch for {b}")
        require(residue*pow(residue,-1,current)%current == 1,
                f"invalid current product inverse for {b}")
        print(f"block {b}: terms={stop-1} batches={batches} first={1+step} "
              f"last={1+step*(stop-1)} successor={1+step*stop} transfer_factor={removed} "
              f"archive_digest={digest.hexdigest()} "
              f"current_residue_sha256={sha256(format(residue,'x').encode()).hexdigest()}",
              flush=True)
    step, raw, old, current, _, _ = rows[35]
    near = 3650447809
    require(near%step == 1 and near <= cutoff and gcd(raw,near) == near and
            gcd(old,near) == gcd(current,near) == 1, "archived raw block-35 control changed")
    print(f"block 35 raw control: {near} divides raw stock and is a unit after both reductions")


def emit(label, target, cutoff, rows):
    step, _, _, current, _, _ = rows[label]
    count = (cutoff-1)//step
    first = 1+step
    window = f"baseline{label}"
    header = f"Old{label}Part"
    target.mkdir(parents=True,exist_ok=True)
    (target / f"OldWindow{label}.lean").write_text("\n".join([
        "import BaselineKernel","", "namespace D13PrimeFloor",
        "set_option maxRecDepth 6500", "set_option maxHeartbeats 6500000","",
        f"def {window} : BaselineWindow :=",
        f"  ⟨NativeD13.stock[{LABELS.index(label)}]'(by decide +kernel), {step}, {first}, {count}⟩",
        f"theorem {window}_valid : {window}.Valid := by decide +kernel",
        f"theorem {window}_label : {window}.block.id = {label} := by decide +kernel",
        "", "end D13PrimeFloor", "",
    ]))
    chunks = []
    lo = 0
    while lo < count:
        depth = min(10,(count-lo).bit_length()-1)
        chunks.append((lo,depth))
        lo += 2**depth
    per_file = 8
    batches = [chunks[i:i+per_file] for i in range(0,len(chunks),per_file)]
    for i in reversed(range(len(batches))):
        prev = f"{header}{i+1}" if i+1<len(batches) else f"OldWindow{label}"
        lines = [f"import {prev}", "", "namespace D13PrimeFloor",
                 "set_option maxRecDepth 6500","set_option maxHeartbeats 6500000",""]
        for lo,depth in reversed(batches[i]):
            hi = lo+2**depth
            inverse = pow(intprod(step,lo+1,hi+1)%current,-1,current)
            tail = f"old{label}From{hi}" if hi<count else ".done _"
            lines.extend([
                f"theorem old{label}From{lo} :",
                f"    PowerCover {window}.block.modulus {window}.first {window}.step {lo} {window}.count := by",
                f"  exact .chunk (depth := {depth}) (inverse := {hex(inverse)})",
                f"    (by decide +kernel) ({tail})", "",
            ])
        if i == 0:
            lines.extend([
                f"theorem inherited{label}_kernel : BlockHasInheritedFloor {window}.block :=",
                f"  inherited_of_power_cover {window}_valid old{label}From0", "",
            ])
        (target / f"{header}{i}.lean").write_text("\n".join(lines+["end D13PrimeFloor",""]))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("ancestry",type=Path)
    parser.add_argument("prior",type=Path)
    parser.add_argument("--generate",type=Path)
    parser.add_argument("--blocks",type=int,choices=LABELS,nargs="+",default=[35])
    parser.add_argument("--generate-only",action="store_true")
    args = parser.parse_args()
    _, cutoff, rows = load(args.ancestry,args.prior)
    if not args.generate_only:
        verify(cutoff,rows)
    if args.generate is not None:
        for label in args.blocks:
            emit(label,args.generate,cutoff,rows)


if __name__ == "__main__":
    main()
