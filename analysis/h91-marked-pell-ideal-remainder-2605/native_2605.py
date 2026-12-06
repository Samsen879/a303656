#!/usr/bin/env python3
"""Pinned #2605 ideal-remainder lift on the true marked D fiber."""
import argparse
import ast
from hashlib import sha256
import json
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
KERNEL = "b37dac214c1febf70e7d9fbe3228f8660efcecd285870b68444d0d3b0c7d98c1"
PINS = {
    "2605-offset_check.py": "ffe4e6861ddbd889e595d26163268b7925ab08a323a7463049892d2d86c2a349",
    "2605-prior_check.py": "c177e3052f5705832be321a21ffa4190fe625f0b55e5add94fe7e2297f3858d3",
    "2605-check.py": "f2bb64c5d3ece3465d38836f343da4f5a3b207a9750c73a207019531107dda81",
    "2605-PROOF.md": "0c2fdd9c56a3f430689b168c29d514e8e2eebcf3646b30c92dafaf0b2e4c4635",
}
if sha256((HERE/"inductive_menu.py").read_bytes()).hexdigest() != KERNEL:
    raise ValueError("wrong polynomial kernel bytes")
from inductive_menu import Ring, Rejected, add, mul, require, scale
from ideal_lift import encode, lift_on_chart, require_depth, verify_identity


def sources():
    out = {}
    for name, pin in PINS.items():
        path = HERE/"source"/name
        raw = path.read_bytes()
        require(sha256(raw).hexdigest() == pin, f"wrong source bytes: {name}")
        if name.endswith(".py"):
            out[name] = ast.parse(raw)
    return out


def binding(body, target):
    (found,) = (node.value for node in body if isinstance(node,ast.Assign)
                and len(node.targets) == 1 and ast.unparse(node.targets[0]) == target)
    return found


def fn(tree, name):
    (found,) = (node for node in tree.body if isinstance(node,ast.FunctionDef)
                and node.name == name)
    return found


def native_parameters(tree):
    offset = tree["2605-offset_check.py"]
    prior = tree["2605-prior_check.py"]
    gamma_node, beta_node = binding(offset.body,"(gamma, beta)").elts
    gamma = ast.literal_eval(gamma_node)
    beta = (ast.literal_eval(beta_node.elts[0]),5*2496966)
    require(ast.unparse(beta_node.elts[1]) == "5 * 2496966", "wrong beta coefficient")
    eps = ast.literal_eval(binding(prior.body,"eps"))
    ell,D = ast.literal_eval(binding(prior.body,"(L, D)"))
    t0_expr = binding(prior.body,"t0")
    prefix = []
    for node in prior.body:
        if isinstance(node,ast.Assign) and node.value is t0_expr:
            break
        prefix.append(node)
    p_choices = ast.literal_eval(binding(prefix,"S").args[0].generators[0].iter)
    require("while a * p < 2 ** 235:" in ast.unparse(fn(prior,"cap")),
            "wrong native cap")
    def cap(p):
        a = 1
        while a*p < 2**235:
            a *= p
        return a
    t0 = 4491+214*prod(map(cap,p_choices))
    n = 35100037+ell*t0
    require(ast.unparse(binding(prior.body,"t0")) == "4491 + 214 * S" and
            ast.unparse(binding(prior.body,"n")) == "35100037 + L * t0",
            "wrong original D fiber")
    require("power((7969, 2520), 10, m), power(eps, n, m)" in ast.unparse(fn(prior,"half")),
            "wrong marked orbit seed")
    require("power(eps, L * D * k, 5 * m)" in ast.unparse(fn(
                tree["2605-check.py"],"original")) and
            "power(v, 10, 5 * m)" in ast.unparse(fn(tree["2605-check.py"],"original")),
            "wrong marked orbit step")
    source_readout = fn(offset,"norm_test")
    require(ast.unparse(binding(source_readout.body,"d")) == "a * a - 250 * b * b" and
            ast.unparse(binding(source_readout.body,"V")) ==
                "100 * b ** 4 + 36 * d * b * b + 5 * d * d", "wrong literal readout")
    return gamma,beta,eps,n,ell*D


def mul10(x,y,modulus=None):
    a,b = x
    c,d = y
    value = (a*c+10*b*d,a*d+b*c)
    return value if modulus is None else tuple(x%modulus for x in value)


def power(x,n,modulus=None):
    value = (1,0)
    while n:
        if n%2:
            value = mul10(value,x,modulus)
        n //= 2
        x = mul10(x,x,modulus)
    return value


def as_original(pair,q):
    a,b5 = pair
    require(b5%5 == 0, "native Pell imaginary coordinate not divisible by five")
    return a%q,b5//5%q


def orbit(gamma,beta,n,stride,q):
    mod = 5*q
    start = mul10(power(gamma,100,mod),power(beta,n,mod),mod)
    step = power(beta,stride,mod)
    return start,step


def reject(action, fragment):
    try:
        action()
    except Rejected as error:
        require(fragment in str(error), f"unexpected rejection: {error}")
        return str(error)
    raise Rejected("false certificate accepted")


def readout(b,d):
    return 625*(100*b**4+36*d*b*b+5*d*d)-3036*d*d


def build():
    gamma,beta,eps,n,stride = native_parameters(sources())
    require(power(eps,10) == beta and gamma[0]**2-10*gamma[1]**2 == 31**2 and
            beta[0]**2-10*beta[1]**2 == 1 and gamma[1]%5 == beta[1]%5 == 0
            and n > 0 and stride > 0,
            "wrong exact norm or orbit")
    p = 11
    ring = Ring(("a","b","d"))
    a,b,d = (ring.vars[x] for x in ring.names)
    sq = lambda x: mul(x,x)
    d2 = sq(d)
    quartic = add(scale(sq(sq(b)),100),scale(mul(d,sq(b)),36),scale(d2,5))
    conic = add(sq(a),scale(sq(b),-250),scale(d,-1))
    base = scale(d2,3036)
    factor = add(sq(a),scale(d,88))
    remainder = mul(sq(a),factor)
    multiplier = add(scale(sq(b),-250),scale(sq(a),-1),scale(d,-89))
    eq = ((conic,multiplier),)
    verify_identity(ring,p,quartic,625,base,remainder,eq)
    charts = {
        "marked": {"a":(0,1),"b":(0,0),"d":(0,0)},
        "lifted": {"a":(0,2),"b":(0,0),"d":(0,0)},
    }
    levels = {name: lift_on_chart(ring,p,remainder,chart) for name,chart in charts.items()}
    for name, depth in (("marked",3),("lifted",5)):
        require_depth(levels[name],depth)
        require(levels[name].depth == depth and levels[name].initial == scale(mul(sq(a),d),8),
                "wrong normalized chart polynomial")

    q = p*p
    seed,step = orbit(gamma,beta,n,stride,q)
    y0,z0 = as_original(seed,q)
    g,h = as_original(step,q)
    require((y0,z0,g,h) == (88,13,1,55), "original 121 residue differs")
    # b is fixed mod 121 on the marked chart, so a has a fixed increment.
    require((g-1)%q == 0 and h*p%q == 0 and 250*h%p == 0,
            "marked chart not invariant")
    slope = ((250*h*z0)%q)//p
    root = (-(y0//p)*pow(slope,-1,p))%p
    require((slope, root) == (3,1), "wrong exact lifted class")

    # Two specified endpoints, evaluated independently at enough precision
    # to distinguish valuations 3 and 5, with no phase search.
    q_hi = p**6
    start,advance = orbit(gamma,beta,n,stride,q_hi)
    d_hi = pow(31,200,q_hi)
    require(d_hi%p == 1, "native norm must be a p-unit")
    controls = {}
    for k,depth,unit_residue in ((0,3,6),(1,5,8)):
        pair = start if k == 0 else mul10(start,advance,5*q_hi)
        x,y = as_original(pair,q_hi)
        require((x*x-250*y*y-d_hi)%q_hi == 0,"bad exact orbit residue")
        numerator = readout(y,d_hi)%q_hi
        normalized,rem = divmod(numerator,p**depth)
        require(rem == 0 and normalized%p == unit_residue, "wrong authentic depth")
        z = x//p**((depth-1)//2)
        require(8*d_hi*z*z%p == unit_residue, "wrong initial-form control")
        controls[str(k)] = dict(valuation=depth,unit_mod_11=unit_residue)

    s3,_ = orbit(gamma,beta,n,stride,p**3)
    x3,y3 = as_original(s3,p**3)
    d3 = pow(31,200,p**3)
    uniform_quartic = 3036*d3*d3*pow(625,-1,p**3)%p**3
    require(uniform_quartic == 660, "wrong uniform quartic residue")
    ambient = readout(y3+p,d3)%p**3
    require(ambient == 484 and (x3*x3-250*(y3+p)**2-d3)%p**2 != 0,
            "same-chart conic counterexample failed")
    negatives = {
        "premature_depth_four": reject(lambda: require_depth(levels["marked"],4),
                                       "does not reach"),
        "premature_lifted_depth_six": reject(lambda: require_depth(levels["lifted"],6),
                                           "does not reach"),
        "nonunit_multiplier": reject(lambda: verify_identity(
            ring,p,quartic,p*625,scale(base,p),scale(remainder,p),
            ((conic,scale(multiplier,p)),)), "not a unit"),
        "forged_coefficient": reject(lambda: verify_identity(
            ring,p,quartic,625,base,add(remainder,mul(sq(a),d)),eq),
            "ideal identity failed"),
    }
    return dict(verdict="EXACT_MARKED_PELL_IDEAL_LIFT",source_norm="31^200",
                seed_mod_121=[y0,z0],step_mod_121=[g,h],
                real_divided_slope=slope,lifted_index_mod_11=root,
                readout_scale=625,reference_coefficient=3036,
                quartic_mod_1331=uniform_quartic,
                ideal_multiplier=encode(ring,multiplier),
                precision={key:{"depth": val.depth,"initial":encode(ring,val.initial)}
                           for key,val in levels.items()},
                actual_controls=controls,ambient_numerator_mod_1331=ambient,
                rejections=negatives)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expect",type=Path)
    opts = parser.parse_args()
    raw = (json.dumps(build(),sort_keys=True,separators=(",",":"))+"\n").encode()
    if opts.expect:
        require(raw == opts.expect.read_bytes(),"ideal lift receipt differs")
    print(raw.decode(),end="")


if __name__ == "__main__":
    main()
