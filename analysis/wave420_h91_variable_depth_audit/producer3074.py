#!/usr/bin/env python3
from fractions import Fraction
from functools import cache
from hashlib import sha256
from math import prod

def window_mean(components, L, U, ascending=False):
    rows = []
    for period, den, loss in sorted(components, key=lambda c: c[0] if ascending else -c[0]):
        atoms = [(a,m,c) for (a,m),c in loss.items() if c]
        tables = {}
        for a,m,c in atoms:
            tables.setdefault(m, {})[a] = c
        rows.append((den, atoms, tuple(tables.items())))
    den = prod(d for d,_,_ in rows)

    @cache
    def inv(m,n):
        return pow(m,-1,n) if n > 1 else 0

    def visit(i,a,m,scale,coef,first,last):
        if first == last:
            k = a+m*first
            for d,_,tables in rows[i:]:
                loss = sum(table.get(k%n,0) for n,table in tables)
                if loss:
                    scale = scale//d*(d-loss)
                    if scale == 0:
                        return 0
            return coef*scale

        answer = coef*scale*(last-first+1)
        for j in range(i,len(rows)):
            d,atoms,_ = rows[j]
            for b,n,c in atoms:
                r = a+m*((b-a)*inv(m,n)%n)
                modulus = m*n
                f = (L-1-r)//modulus+1
                g = (U-r)//modulus
                if f <= g:
                    answer += visit(j+1,r,modulus,scale//d,-coef*c,f,g)
        return answer

    return Fraction(visit(0,0,1,den,1,L,U), den*(U-L+1))


import argparse
from contextlib import redirect_stdout
from io import StringIO
from math import gcd
from pathlib import Path
import os

PINS = {
    "base_plane_verify.py": "c2bb20cafe56260538ed6d7effed32f68f7f690e59ef4a0a9559c0f12a7cd67c",
    "verify.py": "5b5c9761822afdbc707cf51290a250ffd69d44d3ec2797a380fef6559062f250",
}
EXPECTED = "72a2bdabc10241d13c1f07fb16b05564558c4853f6bf85ab2a5017276acb4963"
SRC_ANCHOR = "    ledger.append((sorted(C),P,str(value),len(terms),peak))\n"

def read_components(input_folder):
    for name, digest in PINS.items():
        assert sha256((input_folder / name).read_bytes()).hexdigest() == digest, name
    path = input_folder / "verify.py"
    original = path.read_text()
    assert original.count(SRC_ANCHOR) == 1
    call = "    capture(C, P, powers, terms)\n"
    source = original.replace(SRC_ANCHOR, SRC_ANCHOR + call)
    assert source.replace(SRC_ANCHOR + call, SRC_ANCHOR) == original
    blocks = []
    def capture(C, P, powers, terms):
        m = prod(powers[p] for p in C)
        d = prod(p + 1 for p in P)
        assert all(gcd(m, prev[0]) == 1 for prev in blocks)
        assert all(m % n == 0 and (d * v).denominator == 1 for (a, n), v in terms.items())
        loss = {(a, n): -int(d*v) for (a, n), v in terms.items()}
        loss[0,1] = loss.get((0,1),0) + d
        blocks.append((m, d, loss))
    scope = {"__name__": "pinned_h91_panel", "capture": capture}
    prevdir = Path.cwd()
    try:
        os.chdir(input_folder)
        with redirect_stdout(StringIO()):
            exec(compile(source, str(path), "exec"), scope)
    finally:
        os.chdir(prevdir)
    assert len(blocks) == 92 and len(scope["factors"]) == 103
    return blocks, scope["density"], scope["factors"]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--verify-split", action="store_true")
    args = parser.parse_args()
    blocks, density, factors = read_components(args.inputs.resolve())
    lo, hi = -332904757, 333015868
    actual = window_mean(blocks, lo, hi)
    assert sha256(str(actual).encode()).hexdigest() == EXPECTED
    scale = 10**24
    assert actual.numerator * scale // actual.denominator == 880605872909112270246044
    diff = actual - density
    assert diff.numerator * scale // diff.denominator == -123161849820017231
    a,b = -407,219
    direct = sum(prod(sum(c for residue, m, c in f if k % m == residue)
                      for f in factors.values()) for k in range(a, b+1)) / (b-a+1)
    assert direct == window_mean(blocks, a, b)
    if args.verify_split:
        left = window_mean(blocks, lo, -1, ascending=True)
        right = window_mean(blocks, 0, hi, ascending=True)
        assert (left * (-lo) + right * (hi+1)) / (hi-lo+1) == actual
        print("Signed split and reverse ordering match exactly.")
    print("Signed window mean:", actual)
    print("Exact discrepancy:", diff)
    print("Frozen ledger, enclosures and small direct check passed.")

if __name__ == "__main__":
    main()
