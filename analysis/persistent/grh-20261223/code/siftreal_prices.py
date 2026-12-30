# Replay from here: TMPDIR="$PWD/.work" python3 -I -B -S code/siftreal_prices.py
from math import isqrt
from pathlib import Path
import csv
import sys

R = Path(__file__).resolve().parent / "receipts"
DEC = 10**18
BUDGET = 101611277229**2
OLD = {}
OLD_TOTAL = {}
for line in (R/"bridgesift.txt").read_text().splitlines():
    a = line.split()
    if a[0].isdigit():
        OLD[int(a[1])] = int(a[-1])
    elif a[0] in ("bridgesift", "bridgesift_high"):
        OLD_TOTAL[a[0]] = int(a[-1])
bands = [b for b in OLD if b <= 9973]
small = [11, 13, 17, 19, 23]


def ceiling(x, n):
    return (x*DEC+(1 << n)-1) >> n


def threshold(x):
    return next(n for b, n in [(503, 468), (4001, 460), (9973, 452)] if x <= b)


def rootceil(x):
    r = isqrt(x)
    return r+(r*r != x)


def readtails(path, stop, extra=None):
    with (R/path).open() as f:
        tab = csv.reader(f)
        fields = next(tab)
        assert fields[0] == "code" and fields[-1] == "sum"
        ids = list(map(int, fields[1:-1]))
        expected = [b for b in bands if b <= stop]
        if extra is not None:
            expected.append(extra)
        assert ids == sorted(expected)
        data = {}
        for row in tab:
            code, *prices, total = map(int, row)
            assert code not in data and sum(prices) == total and len(prices) == len(ids)
            data[code] = prices
    assert len(data) == 21
    return ids, data


def tails(ids, data):
    for i, b in enumerate(ids):
        base = data[0][i]
        rej = 2*sum(data[-p][i] for p in small)
        sq = sum(rootceil(data[p][i]) for p in small)**2
        pair = 2*sum(data[p*q][i] for p in small for q in small if p < q)
        yield b, base-rej+sq+pair


def eligible():
    # Independent exact recurrence and a prime list by plain trial division.
    ps = [q for q in range(243, 9974, 2)
          if all(q % p for p in range(3, isqrt(q)+1, 2))]
    out = {}
    with (R/"siftreal_count.csv").open() as f:
        tab = csv.reader(f)
        assert next(tab) == ["q", "step", "threshold", "all", "below", "eligible"]
        for row in tab:
            q, b, n, total, below, count = map(int, row)
            assert q not in out and n == threshold(q)
            assert (1 << (40*(b-1))) < q**427 < (1 << (40*b))
            assert 0 < count == total-below
            out[q] = count
    assert list(out) == ps
    return out


def direct(lo, hi, counts):
    with (R/f"siftreal_{lo}_{hi}.csv").open() as f:
        tab = csv.reader(f)
        hdr = next(tab)
        assert hdr == ["unit", "2^-90", "lo", str(lo), "hi", str(hi)]
        start = lo
        for row in tab:
            assert row[0] == "group"
            x, y, n, num, labels, probes, kept, price = map(int, row[1:])
            assert x == start < y and y <= hi
            assert n == threshold(y)
            assert y in counts and next(b for b in bands if b > x) >= y
            qs = [q for q in counts if x < q <= y]
            assert 1 <= len(qs) <= 64
            assert labels == sum(counts[q] for q in qs)
            assert labels >= num and labels >= probes >= kept > 0
            start = y
            yield next(b for b in bands if b >= y), (num, labels, probes, kept, price)
        assert start == hi


def finer(paid, data, counts):
    extra = 1129
    ids, raw = readtails("siftreal_tail_1129.csv", 1259, extra)
    split = ids.index(extra)
    # Per-prime payment precedes every within-band triangle inequality.
    for key, row in raw.items():
        assert row[:split] == data[key][:split]
        assert sum(row[split:]) == data[key][split]
    tail = dict(tails(ids, raw))
    new = paid.copy()
    print("extra split x y candidates probes kept direct_up tail_up combined_up")
    for x, y in [(997, extra), (extra, 1259)]:
        parts = [row for _, row in direct(x, y, counts)]
        row = [sum(z[k] for z in parts) for k in range(5)]
        d = row[-1]
        new[y] = ceiling(tail[y]+(d << 42), 132)
        print(x, y, *row[1:-1], ceiling(d, 90), ceiling(tail[y], 132), new[y])
    print("refined payment blocks x y price spare_floor")
    x = 241
    for y in [1129, 2503, 4999, 9973]:
        total = sum(v for b, v in new.items() if x < b <= y)
        print(x, y, total, BUDGET//10**6-total)
        assert total*10**6 < BUDGET
        x = y
    original = OLD_TOTAL["bridgesift"]
    value = sum(new.values())
    print("refined total through 9973", value, "saving", original-value)
    print("refined total through 2^24", value+OLD_TOTAL["bridgesift_high"])


def main():
    # Endpoints of the separately replayable prefix scans.
    ends = list(map(int, sys.argv[1:])) or [503, 997, 1999, 4001, 9973]
    stop = ends[-1]
    # The full totals were rounded once for each side, whereas the
    # individual old rows were each separately rounded up.
    assert OLD_TOTAL == {"bridgesift": 49190072955299131,
                         "bridgesift_high": 33673178319733561}
    assert sum(OLD[b] for b in bands) == OLD_TOTAL["bridgesift"]+10
    assert sum(OLD.values()) == sum(OLD_TOTAL.values())+13
    ids, data = readtails("siftreal_tail_9973.csv", 9973)
    head, robust = readtails("siftreal_tail_503.csv", 503)
    # Compare the first four bands against the all-upper DD calculation.
    for key in data:
        if key not in small:
            assert data[key][:len(head)] == robust[key]
    paid_sep = dict(tails(head, robust))
    got = dict(tails(ids, data))
    diff = max(abs(got[b]-paid_sep[b]) for b in head)
    print("first", len(head), "bands max_upward_abs_gap_separate", ceiling(diff, 132))
    hh = {b: t for b, t in got.items() if b <= stop}
    counts = eligible()
    costs = {b: [0]*5 for b in hh}
    lo = 241
    for hi in ends:
        assert hi in bands
        for b, row in direct(lo, hi, counts):
            for i, val in enumerate(row):
                costs[b][i] += val
        lo = hi
    paid = {}
    x = 241
    print("x y length_cut candidates probes kept direct_up tail_up combined_up old_up")
    for b, t in hh.items():
        num, labels, probes, kept, d = costs[b]
        assert t > 0 and d > 0
        v = ceiling(t+(d << 42), 132)
        paid[b] = min(v, OLD[b])
        print(x, b, threshold(b), labels, probes, kept, ceiling(d, 90), ceiling(t, 132), v, OLD[b])
        x = b
    print("sum labels probes kept", *(sum(z[i] for z in costs.values()) for i in range(1, 4)))
    print("sum combined_up old_rows_up", sum(paid.values()), sum(OLD[b] for b in hh))
    print("all q>241 q<2^24 using individually rounded rows", sum(paid.get(b, OLD[b]) for b in OLD))
    print("payment blocks x y price old_price spare_floor")
    for a, b in [(241, 997), (997, 1999), (1999, 4001), (4001, 7919), (7919, 9973)]:
        if b <= stop:
            val = sum(v for x, v in paid.items() if a < x <= b)
            oldval = sum(v for x, v in OLD.items() if a < x <= b)
            print(a, b, val, oldval, BUDGET//10**6-val)
    print("maximal contiguous affordable blocks x y price spare_floor")
    last = 241
    for a in [241]+list(hh)[:-1]:
        val = 0
        for b in hh:
            if b <= a:
                continue
            if (val+paid[b])*10**6 > BUDGET:
                break
            val += paid[b]
            right = b
        if val and right > last:
            print(a, right, val, BUDGET//10**6-val)
            last = right
    if stop == 9973:
        finer(paid, data, counts)


if __name__ == "__main__":
    main()
