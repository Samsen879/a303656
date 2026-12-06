from base64 import b64decode
from hashlib import sha256
from json import loads
from math import gcd, prod
from pathlib import Path
from tempfile import TemporaryDirectory
from sys import argv

def read(commit, path, pin=None):
    raw = (Path(argv[1]) / Path(path).name).read_bytes()
    assert pin is None or sha256(raw).hexdigest() == pin
    return raw

head = "3db32ad09d58e2e614478c3efa588c4c4805144e"
folder = "lean-q6c-native-f34-signed-control/"
env = {"__name__": "fixture"}
exec(read(head, folder + "export_f34.py",
          "3965667194f922206c97f245b5338e2e43464c362c1ed0625513d0859519b12e"), env)
receipt = loads(read(head, folder + "upstream-3337-receipt.json",
                     env["RECEIPT_DIGEST"]))
parent = loads(read("34e9a45740dab59c18303239e30d568f2b555aa5",
                    "d13-true-qp3-f20-fixed-u-closure/pinned-parent.json", "5dc64f1850b87a687104b5c842fd6874f1999b12d23c7b8fd83e16b06716866c"))
with TemporaryDirectory() as tmp:
    path = Path(tmp) / "archive.zip"
    path.write_bytes(b64decode("".join(parent["base64"]), validate=True))
    raw = env["fields"](path)
    d = env["compute"](raw, receipt)

S, A, N, T, sig, g = (d[k] for k in ("S", "A", "N", "T", "sigma", "g"))
C, p = sig + 52*A, 53
M, rem = divmod(C-T*T, 4)
assert rem == 0 and M.bit_length() == 146419 and M % 312 == 217
assert M % p**2 == 901 and gcd(M, sig*sig) == p
for a, z, selected in [(13, 15, p), (-1, 23, p), (2, 18, 1)]:
    assert prod(z*z-c for c in (a, 3, 3*a)) % p == 0
    assert gcd(p, z*z-a) == selected
assert pow(3, 26, p) == p-1

anchor = loads(raw["axes.json"])[0]
aa = int(anchor["a_hex"], 16)
da = anchor["q"] * 3**anchor["ell"] * prod(
    env["cyclotomic_3"](j) for j in anchor["J"])
assert S % da == A % aa == 0
Ta = S//da - 13*da
assert C-Ta*Ta == (A//aa+13*aa)**2
assert ((C-Ta*Ta)//4) % p**2 == 1056

rec = loads(read("4199cd6cf05ed0efc8c2db3f6cd053f22441fce0",
                 "d13-j1-joined-floor-square/receipt.json",
                 "a3f65b2fc16e78ca6c78b9cf7316d900c5c058b4e79895e5211bf57ef10893b8"))
rows = rec["unclosed_state_one_arms"]
lo, hi, step = rows[0][2:]
assert rec["receiver"] == 1694572635 and len(rows) == 7
assert all(row[0] == 1 and row[2:] == [lo, hi, step] for row in rows)
E = rec["denominator"] * 443713
assert N % E == (hi-lo) % step == 0 and gcd(E*N*g*S*step, p) == 1

def upper(u, m):
    t = g*(N//E)*pow(u, -1, m) % m
    return (C-(t-13*S*pow(t, -1, m))**2) % m

m = p*p
labels = [u for u in range(1, p) if upper(u, p) == 0]
lifts = [u+p*j for u in labels for j in range(p)]
zero = [u for u in lifts if upper(u, m) == 0]
assert labels == [2, 13, 40, 51] and zero == [2652, 2610, 199, 157]
shell = set(lifts) - set(zero)
last, inv = (hi-lo)//step, pow(step, -1, m)

def count(u):
    return 1 + (last - ((u-lo)*inv % m))//m

assert len(shell) == 208 and last+1 == 23778161465242558
assert sum(map(count, shell)) == 1760718257305253
assert sum(map(count, zero)) == 33859966486639
for u, modulus, value in [
    (308551509340593417098225, p**2, 424),
    (308551509340593875613521, p**3, 16854),
]:
    assert lo <= u <= hi and (u-lo) % step == 0
    assert upper(u, modulus) == value and N % (E*u) != 0
assert 16854 == 6*p*p and pow(6, 26, p) == 1
