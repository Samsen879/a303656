#!/usr/bin/env python3
"""Authenticate and compare all fixed #693 q=4 signed receipts. No solver runs."""
from ast import literal_eval
from hashlib import sha1, sha256
from pathlib import Path
import json
import sys

P = 11
HERE = Path(__file__).resolve().parent

def checked(path, expected):
    raw = path.read_bytes()
    blob = sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
    assert blob == expected, (path.name, blob)
    return raw

def packed(value):
    return (json.dumps(value, separators=(",", ":")) + "\n").encode()

def move(packet, displacement):
    u, v = displacement
    return {((x+u) % P, (y+v) % P): carry
            for (x, y), carry in packet.items()}

def shift_between(source, target):
    # Every packet has 12 roots, and 12 is 1 in F_11.
    return tuple((sum(p[i] for p in target) - sum(p[i] for p in source)) % P
                 for i in range(2))

def main(input_dir):
    graph = json.loads((HERE / "priority_graph_delta.json").read_bytes())
    manifest = graph["replay_input_manifest"]
    source = {name: checked(input_dir / name, blob)
              for name, blob in manifest["files"].items()}
    ledger_pin = manifest["ledger"]
    original = checked(input_dir / ledger_pin["name"], ledger_pin["blob"])
    parents = {}
    for line in original.decode().splitlines():
        assert line.startswith("parent ")
        q, alpha, beta, parent, depth, n10 = literal_eval(line[7:])
        if q != 4 or depth != 11:
            continue
        assert alpha not in parents and (beta-3*alpha) % P == 4
        assert len(parent) == 32 and parent[0] == 1
        assert all(0 <= coord < P**2 for coord in parent)
        assert n10 == 12*P**35
        parents[alpha] = parent
    assert set(parents) == set(range(P))
    assert len(set(parents.values())) == P

    coverage = json.loads(source["coverage.json"])
    sha_map = {entry["alpha"]:entry["sha256"] for entry in coverage["files"]}
    assert len(coverage["files"]) == len(sha_map) == P
    packets, coarse, picked = {}, [], []
    total = 0
    for alpha in range(P):
        raw = source[f"alpha-{alpha:02}.json"]
        assert sha256(raw).hexdigest() == sha_map[alpha]
        wrapped = json.loads(raw)
        case = wrapped["payload"]
        assert sha256(packed(case)).hexdigest() == wrapped["sha256"]
        assert case["schema"] == "345-signed-q4-eleventh-phase-v1"
        assert case["alpha"] == alpha and case["n11"] == 0
        parent = tuple(case["parent"])
        assert parent == parents[alpha]
        coarse.append(parent)
        total += case["n10"]
        assert case["n10"] == 12*P**35
        record = case["record"]
        assert [row[0] for row in record] == list(range(P))
        picked.append((alpha, parent, record))
        for j, address, pivots, roots, carries in record:
            assert len(address) == 7 and address[-2] == j
            assert pivots == [0, 1]
            assert len(roots) == len(carries) == 12
            signed = {}
            for (x, y, z, w), carry in zip(roots, carries):
                assert 0 <= x < P and 0 <= y < P and z == w == 0
                assert (x, y) not in signed and 0 < carry < P
                signed[x, y] = carry
            packets[alpha, j] = signed
    assert len(coarse) == P and set(coarse) == set(parents.values())
    assert len(set(coarse[:-1] + [coarse[-2]])) == P-1  # same length, wrong join
    assert coverage["parents"] == P
    assert coverage["qualified_mod11_selected_addresses"] == len(packets) == 121
    assert coverage["conditional_branches"] == sum(map(len, packets.values())) == 1452
    assert total == coverage["aggregate_n10"] == 132 * P**35
    assert coverage["aggregate_n11"] == 0

    standard = packets[0, 0]
    offsets = graph["fresh_check"]["result"]["u_alpha"]
    assert len(offsets) == P
    for (alpha, j), packet in sorted(packets.items()):
        u, v = offsets[alpha]
        d = ((u+j*(alpha+1)) % P, (v+j*(8-2*alpha)) % P)
        assert shift_between(standard, packet) == d
        assert move(standard, d) == packet
    for (alpha, j), packet in sorted(packets.items()):
        if j + 1 < P:
            next_chart = packets[alpha, j+1]
            step = ((alpha+1) % P, (8-2*alpha) % P)
            assert shift_between(packet, next_chart) == step
            assert move(packet, step) == next_chart
        if alpha + 1 < P:
            next_alpha = packets[alpha+1, j]
            u, v = offsets[alpha]
            U, V = offsets[alpha+1]
            step = ((U-u+j) % P, (V-v-2*j) % P)
            assert shift_between(packet, next_alpha) == step
            assert move(packet, step) == next_alpha
    sender, receiver = packets[10, 9], packets[10, 10]
    assert sender[10, 1] == receiver[10, 0] == 7
    assert (10, 1) not in receiver and receiver[10, 10] == 1
    wrong = receiver.copy()
    wrong[10, 0], wrong[10, 10] = wrong[10, 10], wrong[10, 0]
    assert set(wrong) == set(receiver) and sorted(wrong.values()) == sorted(receiver.values())
    assert move(sender, (0, -1)) != wrong
    ledger_sha256 = sha256(packed(picked)).hexdigest()
    assert ledger_sha256 == coverage["digest"]
    print("PASS 11 exact original-parent keys, 121 signed packets, 1452 paired entries")
    print("PASS 110 adjacent-chart and 110 adjacent-parent signed translations")
    print("PASS absent old root, carry-swap and duplicate-parent controls")
    print("Inherited signed ledger SHA256:", ledger_sha256)

if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("usage: python3 -I -B replay.py INPUT_DIR")
    main(Path(sys.argv[1]))
