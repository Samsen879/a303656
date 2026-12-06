"""Independent direct enumeration at moduli 3 and 9."""
from collections import Counter
from itertools import product


def det(matrix):
    a, b, c, d = matrix
    return a*d - b*c


def norm(matrix):
    return sum(x*x for x in matrix)


def main():
    bases = list(product(range(3), repeat=4))
    zero = (0, 0, 0, 0)
    singular = {m for m in bases if det(m) % 3 == 0}
    rank_one = singular - {zero}
    raw = Counter(norm(m) % 3 for m in singular)
    reduced = Counter(norm(m) % 3 for m in rank_one)
    assert [raw[i] for i in range(3)] == [1, 16, 16]
    assert [reduced[i] for i in range(3)] == [0, 16, 16]

    vectors = Counter((x*x + y*y) % 9 for x, y in product(range(9), repeat=2))
    assert [vectors[i] for i in range(9)] == [9, 12, 12, 0, 12, 12, 0, 12, 12]

    pool = list(product(range(9), repeat=4))
    assert len(pool) == len(set(pool)) == 6561
    for target, shift in ((3, 2), (6, 4)):
        lifts = [m for m in pool if det(m) % 9 == target]
        fibers = Counter(tuple(x % 3 for x in m) for m in lifts)
        for base in bases:
            assert fibers[base] == (27 if base in rank_one else 0)
        assert len(fibers) == 32 and sum(fibers.values()) == 864
        norms = Counter(norm(m) % 9 for m in lifts)
        assert [norms[i] for i in range(9)] == [0, 144, 144, 0, 144, 144, 0, 144, 144]
        grouped = Counter(norm(m) % 3 for m in lifts)
        assert [grouped[i] for i in range(3)] == [0, 432, 432]
        physical = Counter((shift + target + 5*norm(m)) % 9 for m in lifts)
        assert [physical[j] for j in range(9)] == [
            0 if j % 3 == shift % 3 else 144 for j in range(9)
        ]
    print("Python verified all 81 base fibers for both targets and both norm tables")


if __name__ == "__main__":
    main()
