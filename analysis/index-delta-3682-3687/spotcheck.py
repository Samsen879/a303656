#!/usr/bin/env python3
"""Independent exact diagnostics, with optional pinned source and receipt replay."""
import argparse
from collections import Counter
import csv
from fractions import Fraction as F
from hashlib import sha1, sha256
from math import gcd, isqrt, lcm
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def pell_power(j, mod=None):
    def multiply(a, b):
        x, y = a
        z, w = b
        out = (x*z + 15*y*w, x*w + y*z)
        return out if mod is None else tuple(v % mod for v in out)

    value, power = (1, 0), (4, 1)
    while j:
        if j % 2:
            value = multiply(value, power)
        power = multiply(power, power)
        j //= 2
    return value


def crt(rows):
    x, m = 0, 1
    for a, n in rows:
        common = gcd(m, n)
        if (a-x) % common:
            return None
        reduced = n//common
        k = (a-x)//common * pow(m//common, -1, reduced) % reduced
        x += m*k
        m *= reduced
    return x


def reduce_basis(xs):
    out = []
    for x in sorted(set(xs)):
        if all(x % y for y in out):
            out.append(x)
    return out


def pell_diagnostic():
    q = 698471
    old = [423,1551,4717,19143,99969]
    b1 = reduce_basis(lcm(a,b) for a in old for b in (9,11,53,q))
    b2 = reduce_basis(lcm(a,b) for a in b1 for b in (5,423,1551,4717))
    assert b1 == [423,1551,4717,19143,5298357,69825447399]
    assert b2 == [423,1551,4717,95715,26491785,349127236995]

    # For the small genuine native moduli, test the full return and
    # every possible prime factor in a smaller matrix order.
    for d in (3,5,47,89,709):
        y = pell_power(d)[1]
        assert pell_power(2*d,y) == (1,0)
        assert all(pell_power(j,y) != (1,0) for j in (2,d))
    k0 = lcm(*(2*d for d in (3,47,89,709)))
    assert q > 2 and all(q % x for x in range(2,isqrt(q)+1))
    k1 = lcm(k0,2*q)
    assert (k0,k1,lcm(k1,10)) == (17794482,12428929637022,62144648185110)

    cases = (
        (k0,q,65967792067,32983896033,13230173604,2653350205575810265335659678911410,78060293),
        (k1,5,932651,466325,354407,1909542720021106310386733199164682,869625),
    )
    for k,bad,p,h,a,target,middle in cases:
        retained = [(56,106),(21,297),(0,211),(0,p),(0,1187)]
        assert crt([(0,k),(a,h),*retained]) == target
        for phase in (a,(-1-a)%h):
            assert phase % bad
            assert crt([(0,k*bad),(phase,h),*retained]) is None
        units = []
        for prime, shift in ((211,2),(p,6),(1187,10)):
            modulus = prime**2
            x,y = pell_power(target, modulus)
            u = (x+3*y) % modulus
            raw = (70*u*u+4-shift) % modulus
            assert raw % prime == 0 and raw > 0
            units.append(raw//prime)
        assert units == [92,middle,236]
        print(f"Pell k={k} gives units {units}; k*{bad} rejects both middle phases")
    print(f"Independent minimized basis transition {old} -> {b1} -> {b2}")


def shell_diagnostic():
    B,K,Y,S,H = map(F, ("2/5","1/10","1/2","1/5","2/3"))
    assert K+Y+S == 2*B
    assert 2*B-K == 2*B-S/2 == 7*B/4 == F(7,10)
    assert (H-Y,B-K,B-S/2,3*B/4) == (F(1,6),F(3,10),F(3,10),F(3,10))
    assert F(7,10)-H == F(1,30)
    assert F(5,12)*F(2,25) == F(1,30)
    assert F(1,26)-F(1,30) == F(1,195)

    # Count exact fibres of a different prime-square phase. A nonconstant
    # fibre must be a full coset modulo p, hence a complete root sum zero.
    p,s,k,ell = 19,2,24,7
    summaries = []
    for h in (3,p):
        ell0 = ell if h != p else 0
        residues = [a for a in range(p) if (a*(a+s)) % p]
        stationary = [a for a in residues
                      if (ell0*(a*(a+s))**2-h*k*s*(2*a+s)) % p == 0]
        actual = []
        for a in residues:
            values = Counter((h*k*s*pow(c*(c+s),-1,p*p)+ell0*c) % (p*p)
                             for c in range(a,p*p,p))
            if len(values) == 1:
                assert next(iter(values.values())) == p
                actual.append(a)
            else:
                assert sorted(values.values()) == [1]*p
                assert len({v % p for v in values}) == 1
        assert actual == stationary
        summaries.append(actual)
    assert 0 < len(summaries[0]) <= 4 and len(summaries[1]) == p-2
    print(f"Prime-square p={p}: surviving residues {summaries[0]}; degenerate case {p-2} fibres")
    print("Exact shell exponents: discrepancy 7/10; pointwise prime-square saving 1/195")


def d13_diagnostic(stage=None):
    p = 109
    if stage is not None:
        import json
        anchor = json.loads((stage/"inputs/AXES.json").read_bytes())[1]
        # Recover the algebraic inputs modulo 109 directly from the
        # immutable anchor. cyclo() uses polynomial arithmetic at x=3
        # over the integers to allow exact nonunit reductions.
        from functools import cache
        @cache
        def cyclo(index):
            divisors = {d for i in range(1,isqrt(index)+1) if index%i == 0
                        for d in (i,index//i) if d < index}
            f = 3**index-1
            for d in sorted(divisors):
                f,rem = divmod(f,cyclo(d))
                assert rem == 0
            return f
        B,g = 3**92378,3**22610
        A,S = (B-g)//2,(B+g)//2
        a = int(anchor["a_hex"],16)
        d = anchor["q"]*3**anchor["ell"]
        for j in anchor["J"]:
            d *= cyclo(j)
        b,rb = divmod(A,a)
        t,rt = divmod(S,d)
        K = 169*(a*a+d*d)+b*b+t*t
        U,ru = divmod(K,26)
        assert rb == rt == ru == 0
        assert U % 2**32 == 337744603
        assert sha256(format(U,"x").encode()).hexdigest() == anchor["expected_U_hex_sha256"]
        assert (13*A) % p == 0 and (13*A) % p**2 != 0
        assert K%p == (36+80)%p and (13*S)**2%p == 36*80%p
        print("D13 native anchor regenerated exactly; 109 is saturated")
    roots = [t for t in range(p) if (t*t-36)*(t*t-80)%p == 0]
    assert roots == [6,25,84,103]
    squares = {a*a%p for a in range(1,p)}
    assert 66 in squares and 46 in squares and 76 not in squares
    assert isqrt(436)**2 != 436 and isqrt(4)**2 == 4 and isqrt(gcd(4,2))**2 != gcd(4,2)
    print(f"D13 residue veto {roots}; local square controls 66,46; unsaturated 2 false rejection")


def replay(stage):
    with (HERE/"READBACK.tsv").open(newline="") as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    for row in rows:
        raw = (stage/row["stage_path"]).read_bytes()
        assert len(raw) == int(row["bytes"]), row["path"]
        assert sha256(raw).hexdigest() == row["sha256"], row["path"]
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == row["git_blob"], row["path"]
    print(f"{len(rows)} immutable readback files matched SHA-256 and Git blob")
    for n in (3682,3683,3684,3685,3686,3687):
        d = stage/str(n)
        for line in (d/"SHA256SUMS").read_text().splitlines():
            value,name = line.split(maxsplit=1)
            assert sha256((d/name.removeprefix("*")).read_bytes()).hexdigest() == value
        if n == 3684:
            print("3684 unchanged baseline manifest verified")
            continue
        cmd = [sys.executable,"-I","-B"]
        if n in (3682,3686):
            cmd += ["-O"]
        argv = cmd+["replay.py"]
        expected = "REPLAY.txt" if n in (3682,3686) else "replay.out"
        if n == 3685:
            expected = "receipt.json"
            argv += [str(stage/"inputs/AXES.json"),str(stage/"inputs/COMPACT_STOCK.txt")]
        rr = subprocess.run(argv,cwd=d,check=True,capture_output=True,timeout=120)
        assert rr.stderr == b"" and rr.stdout == (d/expected).read_bytes(), n
        print(f"{n} {expected} byte identical sha256={sha256(rr.stdout).hexdigest()}")
        if n in (3682,3686):
            rr = subprocess.run([sys.executable,"-I","-B","independent.py"],cwd=d,check=True,
                                capture_output=True,timeout=120)
            assert rr.stderr == b""
            print(f"{n} published supplemental CRT sha256={sha256(rr.stdout).hexdigest()} "
                  +rr.stdout.decode().strip())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage",type=Path,help="pinned files at READBACK.tsv stage_path locations")
    args = parser.parse_args()
    stage = args.stage.resolve() if args.stage is not None else None
    if stage is not None:
        replay(stage)
    pell_diagnostic()
    shell_diagnostic()
    d13_diagnostic(stage)


if __name__ == "__main__":
    main()
