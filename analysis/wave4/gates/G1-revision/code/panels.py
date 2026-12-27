"""Retabulate the saved exact X02 round data; no simulation."""
from collections import Counter, defaultdict
import csv
from fractions import Fraction
import gzip
from pathlib import Path
import sys

counts = Counter()
maximum = defaultdict(lambda: (Fraction(-10), ()))
strategies = Counter()
total = 0
for name in sys.argv[1:]:
    with gzip.open(name,"rt",newline="") as stream:
        for row in csv.DictReader(stream):
            total += 1
            m = Fraction(row["M"])
            if int(row["k"]) <= 3 or m <= 0:
                continue
            inflation = (Fraction(row["E_alpha2"])-Fraction(row["diag"]))/m**2
            assert inflation == Fraction(row["inflation"]), (name,row)
            order, schedule, strategy = (row[key] for key in ("order","schedule","strategy"))
            key = (order,schedule)
            counts[key] += 1
            strategies[strategy] += 1
            where = (Path(name).parent.name, row["c"], strategy, row["seed"], row["k"])
            maximum[key] = max(maximum[key],(inflation,where))
assert sum(counts.values())==17424
assert max(x[0] for x in maximum.values())==Fraction(26847800,21316689)
assert max(x[0] for (_,s),x in maximum.items() if s=="0.5")==Fraction(40607,43320)
print("all rows",total,"selected",sum(counts.values()),"strategies",sorted(strategies.items()))
for key in sorted(counts):
    value, where = maximum[key]
    print(*key,counts[key],value,*where)
