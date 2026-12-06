#!/usr/bin/env python3
"""Exact sparse boundary audit of the frozen H91 panel at PR #3120."""
from bisect import bisect_right
from collections import Counter
from hashlib import sha256
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
H, N = 10**15, 10**6
ANCHOR = 1761211992153748
ROOT_DIGEST = "863baffdb340304351aae7fcf2fc50a9c9cbbb169cad5e417464ea62500ac990"


def digest(data):
    return sha256(data).hexdigest()


def orbit_from_sources():
    source = HERE / "prior_roots.py"
    assert digest(source.read_bytes()) == ROOT_DIGEST
    foundation = run_path(str(source))
    r, m, arithmetic = foundation["sources"]()
    return foundation["SignedOrbit"](r, m, arithmetic)


def band(orbit, lo, hi):
    """List all addresses with at least one odd literal valuation."""
    blocked, roots_at_depth_two = set(), []
    raw = 0
    for prime, (period, roots) in orbit.roots.items():
        for root, (lift, _) in roots.items():
            step = prime * period
            first = root + period * (-((root - lo) // period))
            for position in range(first, hi+1, period):
                if (position-lift) % step:
                    blocked.add(position)
                    raw += 1
                else:
                    roots_at_depth_two.append((prime, position))
    depths = Counter()
    for prime, position in roots_at_depth_two:
        depth, _ = orbit.depth(prime, position, 2)
        depths[depth] += 1
        if depth % 2:
            blocked.add(position)
            raw += 1
    return blocked, raw, sorted(depths.items())


def difference(orbit, left, right, start, end):
    outgoing, raw_left, depth_left = band(orbit, left+start, left+end-1)
    incoming, raw_right, depth_right = band(orbit, right+start+1, right+end)
    out = {position-left+1 for position in outgoing}
    inc = {position-right for position in incoming}
    out_ordered, inc_ordered = sorted(out), sorted(inc)

    def counts(s):
        assert start <= s <= end
        return bisect_right(out_ordered, s) - bisect_right(inc_ordered, s)

    anchor = counts(0)

    def relative(s):
        return counts(s) - anchor

    return relative, out, inc, (raw_left, depth_left), (raw_right, depth_right)


def address_control(orbit, s):
    positions = (-H+s-1, H+s)
    return tuple((k, sorted(orbit.direct(k).items())) for k in positions)


def separately_replay_small_overlap(orbit):
    k = 865571009591549
    left, right = k-2, k
    literal = {
        point: dict(orbit.direct(point))
        for point in range(k-4,k+5)
    }
    bad = {point for point, values in literal.items()
           if any(depth % 2 for depth, _ in values.values())}
    assert literal[k][823] == (3,572) and literal[k][1439] == (3,770)
    rel, out, inc, _, _ = difference(orbit, left, right, -2, 4)
    exact = {
        s: (len(bad & set(range(left,right+1)))
            - len(bad & set(range(left+s,right+s+1))))
        for s in range(-2,5)
    }
    assert exact == {s: rel(s) for s in range(-2,5)}
    assert exact == {-2:1,-1:1,0:0,1:0,2:0,3:1,4:1}
    assert k-right == 0 and k-left+1 == 3
    assert 0 in inc and 3 in out and 0 not in out and 3 not in inc
    print("overlap", k, sorted(bad), exact)


def main():
    orbit = orbit_from_sources()
    print("panel", len(orbit.roots), sum(len(roots) for _, roots in orbit.roots.values()))
    separately_replay_small_overlap(orbit)

    relative, out, inc, left_stats, right_stats = difference(orbit, -H, H, -N, N)
    assert (len(out),len(inc)) == (238782,238729)
    assert left_stats[0] == right_stats[0] == 253106
    for label, shifts, bounds, stats in (
        ("out", out, (-H-N,-H+N-1), left_stats),
        ("in", inc, (H-N+1,H+N), right_stats),
    ):
        print("strip", label, bounds, len(shifts), stats,
              digest("".join(f"{s}\n" for s in sorted(shifts)).encode()))

    # These runs cover every shift, using two independent unsigned prefix counts.
    breakpoints = [-N, *sorted(out ^ inc), N+1]
    assert all(a < b for a,b in zip(breakpoints,breakpoints[1:]))
    pieces = [(a,b-1,relative(a)) for a,b in zip(breakpoints,breakpoints[1:])]
    assert sum(b-a+1 for a,b,_ in pieces) == 2*N+1
    assert all(relative(b) == v for a,b,v in pieces)
    low = min(v for _,_,v in pieces)
    high = max(v for _,_,v in pieces)
    min_runs = [(a,b) for a,b,v in pieces if v == low]
    max_runs = [(a,b) for a,b,v in pieces if v == high]
    assert low == -60 and len(min_runs) == 3
    assert min_runs[0] == (134720,134724) and sum(b-a+1 for a,b in min_runs) == 16
    assert high == 152 and max_runs == [(966204,966204)]
    print("extrema", low,min_runs,ANCHOR+low,high,max_runs,ANCHOR+high)

    nonzero = [piece for piece in pieces if piece[2]]
    crossings = [(b,c,v,w) for (_,b,v),(c,_,w) in zip(nonzero,nonzero[1:])
                 if v*w < 0]
    assert len(crossings) == 1076 and crossings[0] == (-596514,-596511,1,-1)
    assert [relative(s) for s in range(-596514,-596510)] == [1,0,0,-1]
    assert [relative(s) for s in range(-14,8)] == [1]+[0]*20+[1]
    assert [relative(s) for s in (966203,966204,966205)] == [151,152,151]
    assert [relative(s) for s in (-N,N)] == [74,127]
    print("crossings", len(crossings),crossings[0], "anchor tie",(-13,6),
          "outer",relative(-N),relative(N))

    paired = out & inc
    assert (len(breakpoints)-2,len(paired),min(paired)) == (424281,26615,-999906)
    assert relative(-999907) == relative(-999906) == 72
    print("steps", len(out|inc),len(out^inc),len(paired),min(paired))
    for s,wanted in ((-999906,(True,True)),(966204,(True,False)),(966205,(False,True))):
        native = address_control(orbit, s)
        assert tuple(any(depth % 2 for _,(depth,_) in values)
                     for _, values in native) == wanted
        print("literal endpoints",s,native,relative(s-1),relative(s))


if __name__ == "__main__":
    main()
