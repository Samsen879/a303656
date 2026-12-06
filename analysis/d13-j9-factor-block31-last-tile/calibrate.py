#!/usr/bin/env python3
"""Seal one of two disjoint, predeclared native j=9 factor-side jobs."""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from json import loads
from math import gcd
from os import fsync
from pathlib import Path
from resource import RUSAGE_CHILDREN, RUSAGE_SELF, getrusage
from runpy import run_path
from subprocess import CalledProcessError, run
from tempfile import NamedTemporaryFile
from time import perf_counter
from types import SimpleNamespace
from zipfile import ZipFile

PREDECESSOR = "4556a8084ab91981bd24a9f22b99af66a77ce5fe2b1795999059982172f53fb0"
SEAM_SOURCE = "05195b57cbae3cf4d2556b9f56bae6c7cb83876806b9dac87335cd046f5b275f"
MASK = "7e3454f18fd33f81c5f9fa5fcd6783d5b5019cdc278280d20ceaba22185d8349"
OLD_PRODUCT = "cb87598c3673f1a59c27786365bbe3ce3d50c937237e97e34df29d6c9e37fc97"
MEMORY = 384 * 1024**2


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def native_cost(w, window, lanes):
    full, short = divmod(window.n, lanes.width)
    require(0 < short < lanes.width and all(0 <= a < w.ALIGNED for a in lanes.starts),
            "native short-clip formula does not apply")
    def words(width):
        count = width // w.ALIGNED
        lo = w.ceildiv(count, 256)
        hi = w.ceildiv(count + 1, 256)
        require(lo == hi, "the clip word count varies with phase")
        return lo * len(lanes.starts)
    visits, unclipped, _ = lanes.prefix_stats(0, window.n - 1)
    mk = dict(full_clips=full, short_positions=short, full_words=words(lanes.width),
              short_words=words(short), prefix_visits=visits, unclipped_words=unclipped)
    mk["all_clip_words"] = full*mk["full_words"] + mk["short_words"]
    require(window.clip_count(lanes.width) == full + 1
            and lanes.prefix_stats(*window.clip(0, lanes.width)["index"])[1] == mk["full_words"]
            and lanes.prefix_stats(*window.clip(full, lanes.width)["index"])[1] == mk["short_words"],
            "packed arithmetic does not match the literal clips")
    return mk


def get_input(args):
    raw = args.predecessor.read_bytes()
    require(digest(raw) == PREDECESSOR, "predecessor source ZIP SHA mismatch")
    with ZipFile(BytesIO(raw)) as zipper:
        old = loads(zipper.read("expected.json"))
        for name in ("factor_min.py", "native_window.py"):
            path = args.prior / name
            require(path.read_bytes() == zipper.read(name), f"untrusted prior file {name}")
    previous = old["verified_factor_subwindow"]
    require(previous["block"] == 31 and previous["gcd"] == 1
            and previous["product_sha256"] == OLD_PRODUCT, "wrong existing exclusion")
    m = SimpleNamespace(**run_path(str(args.prior / "factor_min.py")))
    window, lanes, blocks = m.prepared(args)
    bound, upper, choices = m.parameters(window)
    mask = dict(tags=lanes.tags, starts=lanes.starts, edges=lanes.edges, blocks=lanes.blocks)
    require(digest(m.w.canonical(mask)) == MASK, "native projection mask mismatch")
    p = choices[31]
    start = previous["addresses"]
    require(previous["first"] == p["first"] and previous["step"] == p["step"]
            and previous["last"] == p["first"]+(start-1)*p["step"],
            "a factor overlap or gap exists at the prior prefix")
    total = p["count"]
    degree = args.degree
    full_stop = start + degree**2
    final_start = ((total - 1) // degree**2)*degree**2
    require(degree**2+degree < bound and start < full_stop < final_start < total,
            "invalid denominator bound or job partition")
    require(p["last"] <= upper < p["last"]+p["step"], "wrong shortened factor endpoint")
    return m.w, window, lanes, blocks[31], choices, {
        "full": (start, full_stop), "last": (final_start, total)
    }


def scalar_product(modulus, first, step, lo, stop):
    result = 1
    term = first + step*lo
    for _ in range(lo, stop):
        result = result*term % modulus
        term += step
    return result


def engine(args, modulus, first, step, size):
    degree = args.degree
    groups, tail = divmod(size, degree)
    require(2 <= groups <= degree, "out of engine range")
    before = perf_counter()
    command = ["prlimit", f"--as={MEMORY}:{MEMORY}", "--", str(args.binary.resolve())]
    try:
        proc = run(command, input=f"{modulus} {first} {step} {size} {degree}\n", text=True,
                   capture_output=True, timeout=420, check=True)
    except CalledProcessError as error:
        elapsed = perf_counter() - before
        peak = getrusage(RUSAGE_CHILDREN).ru_maxrss
        raise RuntimeError(f"unsealed engine exit {error.returncode}, {elapsed:.3f} seconds, "
                           f"{peak} KiB child peak RSS, stderr={error.stderr!r}") from error
    elapsed = perf_counter() - before
    peak = getrusage(RUSAGE_CHILDREN).ru_maxrss
    lines = proc.stdout.splitlines()
    require(len(lines) >= 3 and not proc.stderr, "incomplete or noisy engine result")
    tag, n, d, g, r, common, val = lines[-1].split()
    require((tag, int(n), int(d), int(g), int(r)) == ("END", size, degree, groups, tail),
            "engine does not attest the declared shortened geometry")
    product, common = int(val, 16), int(common)
    require(0 <= product < modulus and gcd(product, modulus) == common, "invalid product gcd")
    hits = []
    for line in lines[2:-1]:
        tag, pos, factor = line.split()
        pos, factor = int(pos), int(factor)
        require(tag == "HIT" and 0 <= pos < size and gcd(first + step*pos, modulus) == factor > 1,
                "unvalidated term hit")
        hits.append([pos, factor])
    require(hits == sorted(hits) and len(hits) == len({p for p, _ in hits})
            and bool(hits) == (common > 1), "inconsistent hit list")
    seams = []
    for line, expected in zip(lines[:2], ((0, degree), ((groups-1)*degree, size))):
        tag, lo, hi, val = line.split()
        lo, hi, residue = int(lo), int(hi), int(val, 16)
        require(tag == "SEAM" and (lo, hi) == expected, "seam addresses are displaced")
        require(residue == scalar_product(modulus, first, step, lo, hi),
                "scalar seam and interpolation disagree")
        seams.append(dict(indices=[lo, hi], first=first+step*lo, last=first+step*(hi-1),
                          product_sha256=digest(format(residue, "x").encode())))
    return (dict(groups=groups, tail=tail, gcd=common, hits=hits, seams=seams,
                 product_hex=format(product, "x"),
                 product_sha256=digest(format(product, "x").encode())),
            dict(engine_seconds=elapsed, engine_peak_rss_kib=peak,
                 child_address_space_mib=MEMORY//1024**2))


def main(args):
    setup_start = perf_counter()
    require(args.output is None or not args.output.exists(), "refusing to overwrite a sealed receipt")
    here = Path(__file__).resolve().parent
    require(digest((here/"progression_seams.cpp").read_bytes()) == SEAM_SOURCE, "wrong engine source")
    w, window, lanes, modulus, choices, jobs = get_input(args)
    cost = native_cost(w, window, lanes)
    p = choices[31]
    lo, hi = jobs[args.job]
    if args.tile:
        require(args.job == "full" and args.degree == 16384, "second tile requires the admitted degree")
        lo, hi = hi, hi + args.degree**2
        require(hi <= jobs["last"][0], "tile would overlap the sealed final range")
    first, last = p["first"]+p["step"]*lo, p["first"]+p["step"]*(hi-1)
    degree = args.degree
    if args.job == "last":
        require(hi-lo < degree**2 and (hi-lo) % degree > 0 and last == p["last"],
                "last declared tile is not the original shortened tile")
    setup_seconds = perf_counter() - setup_start
    work_start = perf_counter()
    tested, metric = engine(args, modulus, first, p["step"], hi-lo)
    metric.update(setup_seconds=setup_seconds, run_and_scalar_seconds=perf_counter()-work_start,
                  driver_peak_rss_kib=getrusage(RUSAGE_SELF).ru_maxrss)
    result = dict(physical=window.physical, phase=window.j, key=window.key, projection_sha256=MASK,
                  block=31, block_sha256=w.BLOCK31, predecessor_sha256=PREDECESSOR,
                  authenticated_inputs=dict(projection=w.PROJECTION_PIN, stock=w.J10_PIN),
                  job=args.job, indices=[lo, hi], factor_first=first, factor_last=last,
                  step=p["step"], addresses=hi-lo, degree=degree,
                  current_branch_count=p["count"], all_factor_grid_addresses=sum(c["count"] for c in choices.values()),
                  native_packed=cost, **tested,
                  whole_branch_gcd=None, native_window_status="unresolved")
    if args.output:
        # Receipt promotion follows geometry, product and independent scalar checks.
        with NamedTemporaryFile(dir=args.output.parent, prefix=".unsealed-", delete=False) as file:
            temporary = Path(file.name)
            file.write(w.canonical(result))
            file.flush()
            fsync(file.fileno())
        try:
            args.output.hardlink_to(temporary)  # atomic, fails if a receipt already exists
        finally:
            temporary.unlink()
    print(w.canonical(dict(receipt_sha256=digest(w.canonical(result)), measured=metric,
                           job=args.job, indices=[lo,hi], gcd=tested["gcd"],
                           product_sha256=tested["product_sha256"])).decode(),end="",flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("job", choices=["full", "last"])
    parser.add_argument("--degree", type=int, choices=[16384,32768], required=True)
    parser.add_argument("--tile", type=int, choices=[0,1], default=0)
    parser.add_argument("--predecessor", required=True, type=Path)
    parser.add_argument("--prior", required=True, type=lambda s:Path(s).resolve())
    parser.add_argument("--projection", required=True, type=Path)
    parser.add_argument("--stock-seal", required=True, type=Path)
    parser.add_argument("--binary", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    main(parser.parse_args())
