from ast import Assign, Name, literal_eval, parse
from fractions import Fraction
from hashlib import sha1
from math import isqrt
from pathlib import Path
import sys

PINS = {
    "766": "f0aea002e0460d446db6eb44d3884ccb5da651dc",
    "770": "af474c7cdaf217e6c86f197e7178444bcd9a735e",
}
GOOD = (0, 5, 9, 16, 17, 18, 26, 29)
ETA = (9801, 1820)
IDENTITY = (1, 0)
FORMS = {(1, h) for h in (24, 27, 28, 30, 31, 32, 34, 36, 37, 38,
                         39, 40, 41, 42, 43, 44)}
FORMS |= {(2, h) for h in range(-31, 90, 4)}


def literals(pr, data):
    git_bytes = b"blob " + str(len(data)).encode() + b"\0" + data
    assert sha1(git_bytes).hexdigest() == PINS[pr], pr
    names = {"R", "M", "R0", "M0", "rows", "panel"}
    return {
        n.targets[0].id: literal_eval(n.value)
        for n in parse(data).body
        if isinstance(n, Assign) and len(n.targets) == 1
        and isinstance(n.targets[0], Name) and n.targets[0].id in names
    }


def product(a, b, mod):
    return tuple(
        sum(a[2*i+j] * b[2*j+k] for j in range(2)) % mod
        for i in range(2) for k in range(2)
    )


def power(pair, exponent, mod):
    y, w = pair
    base = (y, 29*w, w, y)
    acc = (1, 0, 0, 1)
    for digit in bin(exponent)[2:]:
        acc = product(acc, acc, mod)
        if digit == "1":
            acc = product(acc, base, mod)
    return acc[0], acc[2]


def target(point, mod):
    z2 = 9 * point[1]**2 % mod
    return z2 * (500*z2 + 180) % mod


def valuation(value, p):
    exp = 0
    while value % p == 0:
        value //= p
        exp += 1
    return exp


def protection(data):
    r, period = data["R"], data["M"]
    assert r-period < 0 < r < period and 2*r != period
    rows = {(c, shift): p for c, shift, p in data["rows"]}
    assert len(rows) == len(data["rows"]) == 27 and rows.keys() <= FORMS
    residues = {}
    for (c, shift), p in rows.items():
        assert p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))
        q = p*p
        assert power(ETA, period, q) == IDENTITY
        value = (c*target(power(ETA, r, q), q) + shift) % q
        assert value and value % p == 0
        assert (c*target(power(ETA, r+period, q), q) + shift) % q == value
        residues[c, shift] = value
    assert power(ETA, r, 4) == power(ETA, period, 4) == IDENTITY
    for p in (7, 11):
        assert power(ETA, r, p*p) == power(ETA, period, p*p) == IDENTITY
    for c, shift in FORMS - rows.keys():
        v = valuation(shift, 2)
        if v <= 4 and shift//2**v % 4 == 3:
            continue
        assert any(valuation(shift, p) in (1, 3) for p in (3, 7, 11))
    assert residues[2, 73] == 4259*4017
    return rows, residues


def run(old, new):
    assert (old["R"], old["M"]) == (new["R0"], new["M0"])
    assert ETA[0]**2 - 29*ETA[1]**2 == 1
    # Degree at most four, so five integer tests establish the six identities.
    for z in range(5):
        a, b = 20*z*z, 10*z*z
        pairs = ((a-6*z,b+12*z), (a-4*z+2,b+8*z+1), (a+4,b+1),
                 (a+3,b+3), (a+5,b-1), (a+2,b+5))
        assert [u*u+v*v-500*z**4-180*z*z for u,v in pairs] == [0,5,17,18,26,29]
    # Norm products for +9 and +16 after substituting y^2=1+29w^2.
    assert (9,9*(30+150),9*30*150) == (9,1620,40500)
    assert (16,4*(4*45+225),4*45*225) == (16,1620,40500)
    assert len(FORMS) == 47 and (1, 44) in FORMS and (1, 45) not in FORMS
    assert [(2, s) in FORMS for s in (-35, -31, 89, 93)] == [False, True, True, False]
    old_rows, old_res = protection(old)
    rows, new_res = protection(new)
    assert rows.keys() == old_rows.keys()
    assert old_rows[1, 36] == 23 and rows[1, 36] == 719
    assert rows[1, 37] == old_rows[1, 37] == 107
    for p, factor in ((23, 9), (43, 21), (59, 3)):
        q = p*p
        assert (target(power(ETA, old["R"], q), q)+13) % q == p*factor
        assert power(ETA, old["M"], q) == IDENTITY
        assert power(ETA, new["R"], p) == power(ETA, new["M"], p) == IDENTITY
    assert (target(power(ETA, new["R"], 23), 23)+36) % 23 == 13
    print("same 47 signed gates in both phases: 27 explicit and 20 elementary")
    print("t+36: old 23 | value, new value mod 23 = 13; new mod 719^2 =", new_res[1,36])
    print("2t+73 mod 4259^2 (both) =", new_res[2,73])
    print("new edge residues 2t-31 mod 1447^2, 2t+89 mod 383^2 =", new_res[2,-31], new_res[2,89])

    assert (new_res[2,-31]+62) % 1447 == 62
    print("wrong-sign control 2t+31 mod 1447 = 62")

    # Re-evaluate the original rational torus points without running either verifier.
    assert len(old["panel"]) == len(set(old["panel"])) == 17
    witnesses = {}
    control = None
    exponent_moduli = set()
    for p, s in old["panel"]:
        assert p % 4 == 3 and p != 29 and all(p % d for d in range(2, isqrt(p)+1))
        q = p*p
        d = pow(1-29*s*s, -1, q)
        point = ((1+29*s*s)*d % q, 2*s*d % q)
        y, w = point
        assert (y*y-29*w*w) % q == 1
        group = p+1 if pow(29, (p-1)//2, p) == p-1 else p-1
        odd = p * (group >> valuation(group, 2))
        exponent_moduli.add(odd)
        for point_to_test in (point, power(ETA, new["R"], q), power(ETA, new["M"], q)):
            assert power(point_to_test, odd, q) == IDENTITY
        t = target(point, q)
        if (p, s) == (23, 3):
            control = (t+13) % q
        for h in range(45):
            residue = (t+h) % q
            if residue and residue % p == 0:
                witnesses.setdefault(h, (p,s,residue))
    assert tuple(sorted(set(range(45)) - witnesses.keys())) == GOOD
    assert control == 230
    assert new["R"] % 16 == 4 and new["M"] % 16 == 0
    print("all 17 odd-order tests passed; odd exponent moduli:", sorted(exponent_moduli))
    print("37 excluded offsets in 0..44; norm offsets:", GOOD)
    print("fixed shift mod 16 = 4; +13 torus witness (p,s,residue) =", (23, 3, control))

    # Original physical cut for N=t+11, which uses the +9 identity and 3^0+5^0.
    for data in (old, new):
        assert target(power(ETA, data["R"], 216), 216) == 0
        assert target(power(ETA, data["R"]+data["M"], 216), 216) == 0
    t = target(ETA, 10**30)
    assert t == 444365752646088000
    a, b = 3*(ETA[0]**2-11*ETA[1]**2), 36*ETA[0]*ETA[1]
    assert a*a+b*b+2 == t+11
    assert t+36 == 430672944**2+508808970**2 and 1 != new["R"]
    n = t+11  # Small n=1 Pell seed exercises real-X endpoints only.
    assert n % 216 == 11
    probes = (Fraction(n,2)-Fraction(1,4), Fraction(n,2),
              n-Fraction(1,4), Fraction(n))
    for X, expected in zip(probes, (False, True, True, False), strict=True):
        assert (X < n <= 2*X) is expected
        assert (X // 1 < n <= (2*X) // 1) is expected
        assert ((X-11)//216 < (n-11)//216 <= (2*X-11)//216) is expected
    print("physical seed control (unprotected): N=t+11 =", n, "in slice 11")


if __name__ == "__main__":
    run(*(literals(pr,Path(path).read_bytes()) for pr,path in zip(PINS, sys.argv[1:], strict=True)))
