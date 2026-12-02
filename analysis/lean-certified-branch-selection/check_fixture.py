import csv
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import sys

path = Path(sys.argv[1])
data = path.read_bytes()
assert sha256(data).hexdigest() == "0021e7f6fb477c2e16df2b9cdb266a18053e6f802311728014a89211d8c895e8", "independent fixture hash mismatch"
with path.open(encoding="ascii", newline="") as inp:
    atoms = list(csv.DictReader(inp))

def mass(selected):
    den = sum((Fraction(a["weight"]) for a in selected), Fraction(0))
    num = sum((Fraction(a["weight"]) for a in selected if a["event"] == "1"), Fraction(0))
    return num, den

f = Fraction
boxes = {
    "a": (f(15, 4), f(17, 4), f(19, 4), f(21, 4)),
    "b": (f(9, 2), f(11, 2), f(13, 2), f(15, 2)),
    "c": (f(11, 4), f(13, 4), f(31, 4), f(33, 4)),
}
scores = {}
print("model SHA-256", sha256(data).hexdigest())
for key, (nl, nu, dl, du) in boxes.items():
    chosen = [a for a in atoms if a[key] == "1"]
    omitted = [a for a in atoms if a[key] == "0"]
    n, d = mass(chosen)
    assert nl <= n <= nu and 0 < dl <= d <= du
    scores[key] = (nl / du, nu / dl)
    print(key, "local", n, d, "score", n/d, "box", *scores[key], "reserve", *mass(omitted))
anchor = scores["a"]
assert anchor[0] == max(lo for lo, _ in scores.values())
next_branch = next(k for k in ("c", "b")
                   if anchor[0] <= scores[k][1] and scores[k][0] <= anchor[1])
assert next_branch == "b"
print("next", next_branch, "overlap witness", anchor[0])
chosen = [a for a in atoms if a["b"] == "1"]
yes = [a for a in chosen if a["atom"] == "0"]
no = [a for a in chosen if a["atom"] != "0"]
outside = [a for a in atoms if a["b"] == "0"]
print("subsplit yes", *mass(yes), "no", *mass(no), "reserve", *mass(outside))
assert mass(atoms) == tuple(sum(x) for x in zip(mass(yes), mass(no), mass(outside)))
print("whole model", *mass(atoms))
