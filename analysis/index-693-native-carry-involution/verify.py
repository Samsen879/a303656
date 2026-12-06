#!/usr/bin/env python3
"""Two pinned charts, no lifting engine or 121-chart sweep."""
from ast import literal_eval
from collections import Counter
from hashlib import sha1, sha256
from itertools import permutations, product
from json import dumps, loads
from math import comb
from pathlib import Path
from sys import argv

P = 11
RECEIPTS = {
    "alpha-00.json": "714af50f4cddb95940fb095a4b377c4eb36fcd65",
    "alpha-01.json": "07a7971bd1ee70d535d38d33528cdbb13eafda26",
    "parent_ledger.txt": "52fcfbed273e6c644e9a56e38ca04c03d4725c99",
    "priority_graph_delta.json": "b83bb8bbd2b2d5519221f18f8de468732b5c7b83",
}


def checked(directory, name):
    raw = (directory / name).read_bytes()
    assert sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == RECEIPTS[name]
    return raw


def plus(x, y):
    return tuple((a+b) % P for a, b in zip(x, y))


def minus(x, y):
    return tuple((a-b) % P for a, b in zip(x, y))


def det(x, y):
    return (x[0]*y[1]-x[1]*y[0]) % P


def shift_poly(coefficients, center, degree=3):
    return tuple(sum(c*comb(k, j)*center**(k-j) for k, c in enumerate(coefficients) if k >= j) % P
                 for j in range(degree+1))


def section_model():
    # Exact section and conic remainder pinned to #3421.
    C = {(0, 0): 7, (1, 0): 7, (0, 1): 2, (2, 0): 2, (1, 1): 8, (0, 2): 5}
    center = (5, 9)
    centered = {
        (i, j): sum(q*comb(a, i)*comb(b, j)*center[0]**(a-i)*center[1]**(b-j)
                    for (a, b), q in C.items() if a >= i and b >= j) % P
        for i, j in C
    }
    assert centered == {(0, 0): 6, (1, 0): 0, (0, 1): 0,
                        (2, 0): 2, (1, 1): 8, (0, 2): 5}
    u = shift_poly((5, 9, 5), 9)
    v = shift_poly((4, 7, 10, 4), 9)
    assert u == (7, 0, 5, 0)
    assert tuple((b+5*a) % P for a, b in zip(u, v)) == (0, 4, 0, 4)
    return {
        plus((x, y), center): (x*(7+5*y*y)+4*y+4*y**3) % P
        for x, y in product(range(P), repeat=2)
        if (6+2*x*x+8*x*y+5*y*y) % P == 0
    }


def chart(directory, ledger, alpha, j, address):
    raw = checked(directory, f"alpha-{alpha:02}.json")
    wrapped = loads(raw)
    case = wrapped["payload"]
    packed = (dumps(case, separators=(",", ":"))+"\n").encode()
    assert sha256(packed).hexdigest() == wrapped["sha256"]
    assert case["schema"] == "345-signed-q4-eleventh-phase-v1"
    assert case["alpha"] == alpha and case["n11"] == 0
    parent = tuple(case["parent"])
    assert len(parent) == 32 and parent[0] == 1 and parent[24] == 47
    assert (4, alpha, (4+3*alpha) % P, parent, 11, 12*P**35) in ledger
    index, signature, axes, low, carry = case["record"][j]
    assert index == j and tuple(signature) == address and axes == [0, 1]
    assert all(z == w == 0 for x, y, z, w in low)
    assert len(low) == len(carry) == 12
    packet = {(x, y): d for (x, y, _, _), d in zip(low, carry)}
    assert len(packet) == 12 and all(0 < d < P for d in packet.values())
    return packet


def reflection(packet):
    # 12 is a unit and equals 1 modulo 11.
    center = tuple(sum(point[i] for point in packet) % P for i in range(2))
    shift = plus(center, center)
    assert all(minus(shift, point) != point for point in packet)
    assert all(packet[minus(shift, point)] == -carry % P for point, carry in packet.items())
    print("center", center, "pairs", len(packet)//2)
    return shift


def affine_counts(packet, reflection_shift):
    # A carry relabel need not be affine in the carry. It must preserve
    # sizes of all carry fibres, so it maps singleton points to singleton points.
    sizes = Counter(packet.values())
    assert sizes == {1: 1, 3: 1, 4: 2, 5: 2, 6: 2, 7: 2, 8: 1, 10: 1}
    singletons = sorted(point for point, d in packet.items() if sizes[d] == 1)
    origin, u, v = next((a,b,c) for a,b,c in permutations(singletons, 3)
                        if det(minus(b,a), minus(c,a)))
    du, dv = minus(u, origin), minus(v, origin)
    inv = pow(det(du, dv), -1, P)

    def classify(images):
        affine, relabels, fixed = 0, [], 0
        for x, y, z in permutations(images, 3):
            dx, dy = minus(y, x), minus(z, x)
            if det(dx, dy) == 0:
                continue

            def transform(point):
                diff = minus(point, origin)
                a, b = inv*det(diff, dv), inv*det(du, diff)
                return tuple((g+a*h+b*k) % P for g, h, k in zip(x, dx, dy))

            if any(transform(point) not in packet for point in packet):
                continue
            affine += 1
            labels = {(d, packet[transform(point)]) for point, d in packet.items()}
            if len(labels) == len(sizes):
                relabels.append((x, y, z))
                fixed += all(a == b for a, b in labels)
        return affine, relabels, fixed

    assert set(classify(singletons)[1]) == {
        (origin, u, v), tuple(minus(reflection_shift, pt) for pt in (origin, u, v))
    }
    unsigned, relabels, fixed = classify(packet)
    assert unsigned == 24 and len(relabels) == 2 and fixed == 1
    print("affine maps: unsigned", unsigned, "carry relabel", len(relabels), "carry fixed", fixed)


def main(directory):
    data = checked(directory, "parent_ledger.txt").decode().splitlines()
    assert all(line.startswith("parent ") for line in data)
    ledger = {literal_eval(line[7:]) for line in data}
    a = chart(directory, ledger, 0, 0, (129, 118, 14, 98, 9, 0, 1))
    b = chart(directory, ledger, 1, 4, (211, 358, 18, 347, 32, 4, 0))
    graph = loads(checked(directory, "priority_graph_delta.json"))
    d = plus(graph["fresh_check"]["result"]["u_alpha"][1], (4*2, 4*6))
    assert d == (1, 10) and {plus(pt, d): r for pt, r in a.items()} == b == section_model()
    assert reflection(a) == (8, 9)
    assert reflection(b) == (10, 7)
    affine_counts(a, (8, 9))
    # A literal unsigned symmetry cannot be repaired by one carry relabel.
    shear = lambda x, y: (x, (5*x-y) % P)
    assert {shear(*pt) for pt in a} == set(a)
    assert a[0, 0] == a[3, 7] == 4
    assert a[shear(0, 0)] == 4 and a[shear(3, 7)] == 10
    print("unsigned adverse: source 4 maps to 4 and 10")
    print("PASS coefficient reflection and two literal charts")


if __name__ == "__main__":
    assert len(argv) == 2 and __debug__
    main(Path(argv[1]))
