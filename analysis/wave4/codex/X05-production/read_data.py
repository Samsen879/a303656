"""Decode the production profile and histogram gzip shards to CSV."""
import argparse
import csv
import gzip
from pathlib import Path
from struct import Struct
import sys

PROFILE = Struct("<IIQI")
CLASSES = Struct("<IQIQIQI")
JOINT = Struct("<III")
CLASSES_NAMES = ("00", "01", "10", "11")
SCALE = 10**18


def records(directory, prefix, schema):
    paths = sorted(directory.glob(f"{prefix}-*.bin.gz"),
                   key=lambda path: int(path.name.rsplit("-", 1)[1].split(".")[0]))
    size = schema.size
    for path in paths:
        shard = int(path.name.rsplit("-", 1)[1].split(".")[0])
        with gzip.open(path, "rb") as stream:
            for data in iter(lambda: stream.read(size * 8192), b""):
                for row in schema.iter_unpack(data):
                    if row[0] // 50_000_000 != shard:
                        raise ValueError(f"wrong output shard for {row[0]}")
                    yield row


def profiles(directory, order):
    corrections = iter(records(directory, f"{order}-classes", CLASSES))
    extra = next(corrections, None)
    for k, count, lo, width in records(directory, f"{order}-profile", PROFILE):
        bounds = ((lo, lo + width),) * 4
        if extra and extra[0] == k:
            bounds = (bounds[0], *((a, a + w) for a, w in zip(extra[1::2], extra[2::2])))
            extra = next(corrections, None)
        if extra and extra[0] < k:
            raise ValueError(f"unmatched class correction for {extra[0]}")
        yield k, count, bounds
    if extra:
        raise ValueError("trailing class corrections")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("kind", choices=("top", "top_pp", "joint"))
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    if args.kind == "joint":
        writer.writerow(("top", "j", "count"))
        writer.writerows(records(args.directory, "joint", JOINT))
    else:
        writer.writerow(("k", "count", "class", "M_lo", "M_hi", "kM_lo", "kM_hi", "denominator"))
        for k, count, bounds in profiles(args.directory, args.kind):
            for c, (lo, hi) in zip(CLASSES_NAMES, bounds):
                writer.writerow((k, count, c, lo, hi, k * lo, k * hi, SCALE))


if __name__ == "__main__":
    main()
