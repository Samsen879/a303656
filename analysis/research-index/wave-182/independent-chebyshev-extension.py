"""Rebuild the active support with Cipolla/BSGS, then add the primitive column."""
from hashlib import sha256
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
prior = run_path(str(root / 'independent-chebyshev.py'))
R, P = prior['R'], [5] + prior['active']
J, Q, eligible, index = (prior[k] for k in ('J', 'Q', 'eligible', 'index'))
eliminate, leg = prior['eliminate'], prior['leg']

def digest(rows, width):
    return sha256(b''.join(v.to_bytes(width, 'little') for v in rows)).hexdigest()

assert digest(R, 616) == '9653e413692dcb0cca4c0f88b4f8344a9385f60d86d516ba4781c172c62169e0'
assert digest([prior['MASK']], 616) == '31b63c43ab58363a2c83448a0f976f808996f8b614fb9083d0eac47f019f9b8a'
assert sha256(','.join(map(str, P[1:])).encode()).hexdigest() == '931c50343c64ee9a66dde81be6a505da9d681f553f5c83fcf969c31baa396f45'

short = []
for row in R:
    stripped = row & ((1 << len(J)) - 1)
    projected = stripped
    source_offset = target_offset = len(J)
    for q in Q:
        indices = eligible[q]
        width = len(indices)
        minus = (row >> source_offset) & ((1 << width) - 1)
        plus = (row >> (source_offset + width)) & ((1 << width) - 1)
        parity_ratio = sum((((stripped >> j) ^ (stripped >> index[q*J[j]])) & 1) << i
                           for i, j in enumerate(indices))
        assert plus == (minus ^ parity_ratio)
        projected |= minus << target_offset
        source_offset += 2 * width
        target_offset += width
    assert (source_offset, target_offset) == (4928, 2800)
    short.append(projected)
assert digest(short, 350) == 'edf2e43c6fc5aedd8ecce33343c8d0484180636930562873371a60850b92d5a5'
old_basis, deps = eliminate(short)
assert len(old_basis) == 767
assert [(P[i], r, v.bit_count()) for i, r, v in deps] == [(578581, 0, 408), (578693, 1, 378)]

def delta(n):
    if not n:
        return 1, 0
    a, b = delta(n // 2)
    a, b = a*a + 10*b*b, 2*a*b
    return (19*a + 60*b, 6*a + 19*b) if n % 2 else (a, b)

base = prior['BASE']
assert delta(5) == (base[0], 5*base[1])
A, B = delta(9)
D = (2*A)*(2*A + 1) - 1
assert (A, D) == (82094249361619, 26957863112990890544619927881)
assert delta(45)[1] % D == 0 and D % 10 in (1, 3, 7, 9) and prior['common'] % 9 == 0
signs = [leg(D, p) for p in P]
assert all(signs)
change = sum((s < 0) << i for i, s in enumerate(signs))
assert [(change & v).bit_count() % 2 for _, _, v in deps] == [0, 1]
extended = [v | ((s < 0) << 2800) for v, s in zip(short, signs)]
basis, relations = eliminate(extended)
assert len(basis) == 768 and [(P[i], r) for i, r, _ in relations] == [(578581, 0)]

# Perform dense right-pivot elimination on explicit augmented row words.
shifted = [(v << 1) | (int(i == 0) ^ (signs[i] < 0)) for i, v in enumerate(short)]
pivots = []
for c in range(2800, 0, -1):
    j = len(pivots)
    choice = next((k for k in range(j, len(shifted)) if (shifted[k] >> c) & 1), None)
    if choice is None:
        continue
    shifted[j], shifted[choice] = shifted[choice], shifted[j]
    pivots.append(c)
    for k in range(j+1, len(shifted)):
        if (shifted[k] >> c) & 1:
            shifted[k] ^= shifted[j]
assert shifted[len(pivots):] == [0, 0]
x = 0
for c, v in reversed(list(zip(pivots, shifted))):
    x |= ((v & 1) ^ ((x & (v >> 1)).bit_count() % 2)) << (c-1)
mask = x | (1 << 2800)
assert [(r & mask).bit_count() % 2 for r in extended] == [1] + [0]*768
assert mask.bit_count() == 397
assert digest([mask], 351) == '11bf6bca0b2491dda23a69723c6c298a4c2d37a019123aeacc991027d5ccb6e6'
print('compressed', len(short), target_offset, digest(short, 350))
print('published mask', prior['MASK'].bit_count(), digest([prior['MASK']], 616))
print('new legal column', D, 'coefficient/augmented rank 768; 397 mask', digest([mask], 351))
