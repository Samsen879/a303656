#!/usr/bin/env python3
"""Two certified residue cells on the original #1948 H91 anchored class."""
import argparse
import ast
from dataclasses import asdict, replace
from fractions import Fraction
from hashlib import sha256
import json
from math import gcd, isqrt
from pathlib import Path

from orbit_cosets import Cell, Cycle, Rejected, evaluate, require

HERE = Path(__file__).resolve().parent
SOURCE = {
    "1948-h91_crossphase.py": "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70",
    "1948-factor_height.py": "d219df927907e50cfa1660d53550bfff7bba52ab833b5b2374247bfc28b3e0e8",
    "1948-theorem.md": "974d303efc6bde8623764d63ca52560ce6ebfad69cf8acf9f2a0bfcc155954a8",
}


def pinned_sources():
    out = {}
    for name, pin in SOURCE.items():
        raw = (HERE/"source"/name).read_bytes()
        require(sha256(raw).hexdigest() == pin, f"wrong source bytes for {name}")
        if name.endswith(".py"):
            out[name] = ast.parse(raw)
    return out


def binding(tree, target):
    (value,) = (node.value for node in tree.body if isinstance(node,ast.Assign)
                and len(node.targets) == 1 and ast.unparse(node.targets[0]) == target)
    return value


def power_mod(base,n,q):
    def product(a,b):
        x,y = a
        z,w = b
        return (x*z+250*y*w)%q, (x*w+y*z)%q
    value = (1,0)
    while n:
        if n%2:
            value = product(value,base)
        n //= 2
        base = product(base,base)
    return value


def crt(a,m,b,n):
    require(gcd(m,n) == 1, "noncoprime native CRT branches")
    return a+m*((b-a)*pow(m,-1,n)%n),m*n


def linear_matrix(pell):
    a,b = pell
    return ((a,250*b),(b,a))


def reject(action, fragment):
    try:
        action()
    except Rejected as error:
        require(fragment in str(error), f"unexpected rejection: {error}")
        return str(error)
    raise Rejected("false certificate accepted")


def build():
    source = pinned_sources()
    orbit = source["1948-h91_crossphase.py"]
    height = source["1948-factor_height.py"]
    E,S,base = (ast.literal_eval(binding(orbit,name)) for name in ("E","S","BASE"))
    p = ast.literal_eval(binding(height,"p"))
    require(p == 213247 and all(p%d for d in range(2,isqrt(p)+1)), "wrong native prime")
    require(base[0]**2-250*base[1]**2 == 1 and E > 0 and S > 0, "wrong native orbit")
    (loop,) = (n for n in height.body if isinstance(n,ast.For)
               and ast.unparse(n.target) == "(p, b, u)")
    t,m = 0,1
    for prime, address, _ in ast.literal_eval(loop.iter):
        t,m = crt(t,m,address,prime**4)
    t,m = crt(t,m,0,2)
    t,m = crt(t,m,(p*p-E)*pow(S,-1,p**3)%p**3,p**3)
    require((t,m) == (8784575327176108268279124,13031136386507535077855486),
            "wrong native subclass")

    k,y0 = (Fraction(*(ast.literal_eval(arg) for arg in call.args))
            for call in binding(height,"(k, y0)").elts)
    require((k,y0) == (Fraction(-56,325),Fraction(43192,325)), "wrong signed anchor")
    a,b = -k.numerator,k.denominator
    H = int(b*y0)
    A,B,C = 17600*b*b+2*a*b, a*(2*b-a), 356*a*b
    total = A+B
    r = C-total
    require(H == b*y0 and H*H == total+C, "wrong native anchor equation")
    require(r%p == 99472, "wrong native anchored constant")

    q = p**4
    seed = power_mod(base,E+S*t,q)
    step = power_mod(base,S*m,q)
    require(step == (q-1,0) and seed[0] == 53794*p**3 and seed[1]%p,
            "the pinned native Pell controls differ")
    opposite = tuple(-x%q for x in seed)
    plus = Cell("plus",seed,"minus")
    minus = Cell("minus",opposite,"plus")
    cycle = Cycle(q,seed,linear_matrix(step),(0,0),"plus",(plus,minus))

    # The literal coefficient readout from #1948.
    P = ((H*H,(0,0)),(500*total,(0,2)))
    offsets = {"plus":r,"minus":r}
    cycle.quotient(P,q,offsets)
    # One phase alone cannot transport its own label.
    one_cell = replace(cycle,cells=(replace(plus,successor="plus"),))
    dropped = reject(one_cell.verify,"wrong phase transition")
    extraneous = replace(cycle,cells=(*cycle.cells,Cell("origin",(0,0),"origin")))
    unreachable = reject(extraneous.verify,"unreachable phase")
    wrong_branch = reject(lambda: cycle.quotient(P,q,{"plus":r,"minus":r+1}),
                          "readout fails on phase minus")
    wrong_precision = reject(lambda: cycle.quotient(P,p**6,offsets),
                             "cycle precision")
    require(tuple((x+y)%q for x,y in zip(seed,opposite,strict=True)) == (0,0)
            and gcd(2,q) == 1,"invalid affine-hull control")
    at_origin = (evaluate(P,(0,0),q)-r)%q
    require(at_origin%p != 0, "midpoint does not obstruct the affine hull")

    # Identity on the exact Pell orbit:
    # P-r = 2*(A+B)*X^2 - 2*(A+B)*(X^2-250*Z^2-1).
    require((H*H-r,500*total) == (2*total,2*total*250), "wrong conic refinement")
    require((2*total)%p != 0, "anchor coefficient must be a p-unit")
    quotient_residues = []
    for cell in cycle.cells:
        x,rem = divmod(cell.residue[0],p**3)
        require(rem == 0 and x%p, "native real-coordinate depth is not exactly three")
        require((cell.residue[0]**2-250*cell.residue[1]**2-1)%q == 0,
                "pin does not lie on the Pell conic")
        quotient_residues.append(2*total*x*x%p)
    require(quotient_residues[0] == quotient_residues[1] != 0,
            "wrong exact-depth normalized residue")

    # Two representatives of the same plus cell disagree at the extra precision.
    x,z = seed
    high = [(evaluate(P,point,p**6)-r)%p**6 for point in ((x,z),(x,z+q))]
    require((high[1]-high[0])%(p*q) != 0 and all(v%q == 0 for v in high),
            "extra precision should require more than the two-cell relation")
    return dict(verdict="AUTHENTIC_H91_TWO_COSET_QUOTIENT",
                prime=p,index_offset=t,index_stride=m,reference=r,certificate=asdict(cycle),
                source_anchor=dict(A=A,B=B,C=C,H=H,k=str(k)),
                affine_midpoint=(0,0),midpoint_numerator_mod_q=at_origin,
                midpoint_numerator_mod_p=at_origin%p,
                actual_numerator_valuation=6,normalized_unit_mod_p=quotient_residues[0],
                high_precision_same_cell=high,
                rejections=dict(omitted_phase=dropped,unreachable_phase=unreachable,
                                wrong_phase_offset=wrong_branch,
                                insufficient_precision=wrong_precision))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--expect",type=Path)
    args = ap.parse_args()
    receipt = (json.dumps(build(),sort_keys=True,separators=(",",":"))+"\n").encode()
    if args.expect:
        require(receipt == args.expect.read_bytes(),"exact receipt differs")
    print(receipt.decode(),end="")


if __name__ == "__main__":
    main()
