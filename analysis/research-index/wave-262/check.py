"""Verify the frozen archives and independently replay exact Wave 262 controls."""
from argparse import ArgumentParser
from collections import Counter
from csv import DictReader
from fractions import Fraction as F
from gzip import decompress
from hashlib import sha256
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent


def combine(dist, law):
    result = Counter()
    for a, mass in dist.items():
        for b, weight in law.items():
            result[a+b] += mass*weight
    return result


def third_factor(move, primes):
    uniform = prod(F(p, p-1) for p in primes)
    dist = Counter({0: F(1)})
    if "block" not in move:
        ell = move["ell"]
        for p in primes:
            next_dist = Counter()
            for loss, mass in dist.items():
                hit = F(ell-loss, p)
                next_dist[loss+1] += mass*hit
                next_dist[loss] += mass*(1-hit)
            dist = next_dist
        assert sum(dist.values()) == 1
        return sum(mass*(F(ell, ell-loss)/uniform)**3 for loss, mass in dist.items())
    cert = move["certificate"]
    ell = cert["ell"]
    n = ell*ell
    cap = cert["survivors_lower"]
    strict = {row["p"]: row["nonzero_max"] for row in cert["mixed"]}
    for p in primes:
        if p in strict:
            m = strict[p]
            outside = F(n-ell, p*m)
            law = Counter({ell: F(1, p)})
            law[m] += outside
            law[0] += 1-F(1, p)-outside
        else:
            law = {0: 1-F(ell, p), ell: F(ell, p)}
        assert sum(law.values()) == 1 and min(law.values()) >= 0
        assert sum(loss*mass for loss, mass in law.items()) == F(n, p)
        dist = combine(dist, law)
    assert sum(dist.values()) == 1

    def upper(loss):
        remaining = n-loss
        return F(1, max(remaining, cap))**3*(1+F(3*max(cap-remaining, 0), cap))

    return (F(n)/uniform)**3*sum(mass*upper(loss) for loss, mass in dist.items())


def verify_m1(full):
    path = HERE.parent/"wave-261"/"M1-source.zip"
    assert sha256(path.read_bytes()).hexdigest() == "02be91f7e76103346812abc443721ae5b8983769c0c2aefc780e23940ee6ad55"
    with ZipFile(path) as z:
        def read(p):
            return z.read("A303656_round3/"+p)

        moment = loads(read("agent_audit/moment_continuation_results.json"))["3"]
        m3 = F(moment["M_new_num"], moment["M_new_den"])
        if full:
            raw = read("agent_audit/source166/sf35803_extension_certificate.json.gz")
            assert sha256(raw).hexdigest() == "3700141f7ecac7b7cc20e4e4f0a1e304e841a0b994e347ec8b8975cead04e540"
            moves = [(m, tuple(p for p in sorted(m["rows"]) if p % 4 == 3))
                     for m in reversed(loads(decompress(raw))["moves"])]
            moves = [(m, ps) for m, ps in moves if ps]
            assert (len(moves), sum(len(ps) for _, ps in moves)) == (701, 1914)
            primes = (379, 4159, 1783, 163, 811)
            assert tuple(p for _, ps in moves[9:12] for p in ps) == primes
            continuation, grid = F(1), 10**40
            for i, (move, ps) in enumerate(moves):
                if i < 5 or i in (9, 10, 11):
                    continue
                continuation *= third_factor(move, ps)
                continuation = F(-((-continuation.numerator*grid)//continuation.denominator), grid)
            den = prod(primes)
            uniform = prod(F(p, p-1) for p in primes)
            cases = []
            for row in DictReader(read("root_audit/cube_histograms.csv").decode().splitlines()):
                bins = [int(row[f"h{j}"]) for j in range(28)]
                assert bins[0] == bins[1] == 0 and sum(bins) == den
                assert sum(j*v for j, v in enumerate(bins)) == 27*prod(p-1 for p in primes)
                cases.append(sum(F(bins[j], den)*(F(27, j)/uniform)**3 for j in range(2, 28)))
            assert len(cases) == 511
            assert m3 == continuation*max(cases)/F(1095*3220063, 1575*2268000)**3

        bins = Counter()
        per_slice = Counter()
        canonical = [[] for _ in range(216)]
        norm = Counter((x*x+y*y) % 8 for x in range(8) for y in range(8))
        for row in DictReader(read("agent_audit/physical_histogram.csv").decode().splitlines()):
            r, phase, k, count = (int(row[key]) for key in ("slice", "phase", "k", "count"))
            c, d = divmod(phase, 18)
            kappa = F(norm[(r-pow(3, c, 8)-pow(5, d, 8)) % 8], 8)
            assert kappa in (1, 2) and 1095 <= k <= 1575
            bins[kappa, k] += count
            per_slice[r] += count
            canonical[r].append((phase*1576+k, count))
    assert all(per_slice[r] == 3220063 for r in range(216))
    encoded = "".join("".join(f"{key}:{count};" for key, count in sorted(row))+"\n"
                      for row in canonical).encode()
    assert sha256(encoded).hexdigest() == "265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0"
    physical = sum(count*F(1095, k)**3/kappa**2 for (kappa, k), count in bins.items())
    bound = m3*physical/(216*3220063)
    assert F(299479727206, 10**12) < bound < F(299479727207, 10**12) < F(31, 100)
    print("M1 mixed inverse moment < 0.299479727207 < 31/100, 695533608 physical occurrences.")
    if full:
        print("Third inverse-moment continuation and the maximum of 511 cubes rebuilt exactly.")


def verify_m4():
    path = HERE/"M4-source.zip"
    assert sha256(path.read_bytes()).hexdigest() == "57668b80cb134e83956fdf7cfbe7c8b4915da234c80ccc58385050bfda87d958"
    root = "A303656_M4_round3/"
    with ZipFile(path) as z:
        raw = z.read(root+"MANIFEST.sha256")
        assert sha256(raw).hexdigest() == "25b5ad7a54693b29bdc7d6912ef17c62fec3c2b2b0501719847115ac40f4d62b"
        rows = [line.split(None, 1) for line in raw.decode().splitlines()]
        expected = {root+name for _, name in rows}|{root+"MANIFEST.sha256"}
        assert len(rows) == 48 and len(expected) == 49
        members = [info.filename for info in z.infolist() if not info.is_dir()]
        assert set(members) == expected and len(members) == 49
        for digest, name in rows:
            assert not PurePosixPath(name).is_absolute() and ".." not in PurePosixPath(name).parts
            assert sha256(z.read(root+name)).hexdigest() == digest

    h, lo, hi = 24, 20000-754, 40000-754
    coords = {}
    for x in range(isqrt(hi+h)+1):
        for y in range(x, isqrt(hi+h-x*x)+1):
            coords.setdefault(x*x+y*y, (x, y))
    for alpha, counts in ((73, (93, 31)), (181, (92, 34))):
        physical = [m for m in range(lo+1, hi+1) if m % 216 == alpha]
        assert all(gcd(m, m+h) == 1 for m in physical)
        hits = [m for m in physical if m in coords and m+h in coords]
        assert (len(physical), len(hits)) == counts, (alpha, len(physical), len(hits))
    assert coords[19729] == (60, 127) and coords[19753] == (68, 123)
    assert coords[19945] == (8, 141) and 19969 not in coords
    assert 19969 == 19*1051
    for p in (7, 11, 19, 23):
        def v1(n):
            return n % p == 0 and n % (p*p) != 0

        good = sum(not (v1(r) or v1(r+h)) for r in range(p*p))
        assert F(good, p*p) == 1-F(2, p)+F(2, p*p)
    for panel in ((7, 11), (11, 19, 23)):
        signed = prod(1-F(1, p*p) for p in panel)
        even, odd = F(0), F(0)
        for mask in range(1 << len(panel)):
            term = prod(F(1, p*p) for j, p in enumerate(panel) if mask & (1 << j))
            if mask.bit_count() % 2:
                odd += term
            else:
                even += term
        assert signed-even == -odd
    print("M4 archive: 48 manifest entries and exact inventory verified.")
    print("M4 actual gap-24 controls and exact signed parity-strip product passed.")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    verify_m1(args.full)
    verify_m4()
