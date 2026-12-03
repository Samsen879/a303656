#!/usr/bin/env python3
"""Native #1286 quotient-lattice controls with no large Pell coordinates."""
import argparse
import ast
from dataclasses import asdict
from hashlib import sha256
import json
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
KERNEL = "b37dac214c1febf70e7d9fbe3228f8660efcecd285870b68444d0d3b0c7d98c1"
PINS = {
    "1286-proof.md": "862661a87ecc5256c57727cf26529adb196d6acba6ec549ac32d674d2a31a542",
    "1286-verify.py": "a59c443685f06c69d6a5d8dfe34f9cb66d8d512a60140fcb27602c4390dfae3e",
    "1286-verify_nine.py": "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06",
    "1434-base_plane_verify.py": "c2bb20cafe56260538ed6d7effed32f68f7f690e59ef4a0a9559c0f12a7cd67c",
}
if sha256((HERE/"inductive_menu.py").read_bytes()).hexdigest() != KERNEL:
    raise ValueError("wrong polynomial kernel bytes")
from inductive_menu import Ring, Rejected, add, mul, require, scale
from quotient_lattice import Lattice, affine_orbit, identity_lattice, readout, residue


def get_sources():
    out = {}
    for name, pin in PINS.items():
        raw = (HERE/"source"/name).read_bytes()
        require(sha256(raw).hexdigest() == pin, f"wrong source bytes for {name}")
        if name.endswith(".py"):
            out[name] = ast.parse(raw)
    return out


def assignment(body, target):
    (value,) = (node.value for node in body if isinstance(node,ast.Assign)
                and len(node.targets) == 1 and ast.unparse(node.targets[0]) == target)
    return ast.literal_eval(value)


def reconstruct(sources):
    nine = sources["1286-verify_nine.py"]
    frozen = sources["1434-base_plane_verify.py"]
    r,m = assignment(nine.body,"(R, M)")
    for _,_,_,r0,m0 in assignment(nine.body,"ROWS"):
        d = gcd(m,m0)
        require((r0-r) % d == 0, "incompatible CRT indices")
        q = m0//d
        r = (r + m*((r0-r)//d * pow(m//d,-1,q) % q)) % (m*q)
        m *= q
    require((r,m) == tuple(assignment(frozen.body,name) for name in ("R","M"))
            and 0 < r < m, "native orbit changed")
    (fn,) = (node for node in frozen.body if isinstance(node,ast.FunctionDef)
             and node.name == "pell")
    unit, beta = assignment(fn.body,"(a, b)")
    require(unit == (1,0) and beta[0]**2 - 250*beta[1]**2 == 1, "wrong Pell unit")
    pinned_assert = "norm(-2 - 4 * u, 1 + 6 * u) == C(Z)"
    require(any(isinstance(n,ast.Assert) and ast.unparse(n.test) == pinned_assert
                for n in sources["1286-verify.py"].body), "wrong native alpha formula")
    return r,m,beta


def power_mod(beta,n,q):
    def product(first,second):
        a,b = first
        c,d = second
        return (a*c+250*b*d)%q, (a*d+b*c)%q
    value = (1,0)
    while n:
        if n % 2:
            value = product(value,beta)
        n //= 2
        beta = product(beta,beta)
    return value


def matrix(pair):
    a,b = pair
    return ((a,250*b),(b,a))


def reject(action, expected):
    try:
        action()
    except Rejected as err:
        require(expected in str(err), f"unexpected rejection: {err}")
        return str(err)
    raise Rejected("invalid certificate accepted")


def sq(p):
    return mul(p,p)


def native():
    r,m,beta = reconstruct(get_sources())
    seed = power_mod(beta,r,10)
    step = power_mod(beta,m,10)
    ell = Lattice((seed[0]%5,seed[1]),((5,0),(0,10)),((2,0),(0,1)),10)
    affine_orbit(ell,seed,matrix(step),(0,0))

    ring = Ring(("y","w"))
    y,w = (ring.vars[name] for name in ring.names)
    one = ring.one
    z = scale(mul(y,w),2)
    zz = sq(z)
    z_grid = residue(ring,(z,),20,(8,),ell,2)

    # Raw coordinates are twice the coefficients of 1 and sqrt(-11).
    order_numerators = Lattice((0,0),((2,1),(0,1)),((1,-1),(0,2)),2)
    alpha_raw = (add(scale(one,-3),scale(zz,-2)), add(one,scale(zz,6)))
    order_grid = readout(ring,alpha_raw,1,ell,order_numerators,4)
    alpha = (add(scale(one,-2),scale(zz,-4)),alpha_raw[1])
    u,v = alpha
    require(add(scale(u,2),v) == alpha_raw[0], "bad alpha basis change")
    norm_alpha = add(sq(u),mul(u,v),scale(sq(v),3))
    require(norm_alpha == add(scale(sq(zz),100),scale(zz,36),scale(one,5)),
            "source norm identity failed")

    # Multiply by omega-2 using omega^2=omega-3.
    ratio_numer = (add(scale(one,5),scale(zz,22)),scale(zz,-8))
    p,q = ratio_numer
    require((add(scale(p,-2),scale(q,-3)),add(p,scale(q,-1))) ==
            (scale(u,5),scale(v,5)), "bad dyadic-ratio identity")
    ratio_dyadic = residue(ring,ratio_numer,16,(5,0),ell,4)
    ratio_five = residue(ring,ratio_numer,5,(3,3),ell,4)
    noninteger = reject(lambda: readout(ring,ratio_numer,5,ell,identity_lattice(2),4),
                        "readout divisibility fails")

    # The source's conditional relative norm of U+iV, followed by 2+i.
    # U=(a+b*sqrt(-11))/2 and V=(c+d*sqrt(-11))/2.
    fields = Ring(("a","b","c","d"))
    a,b,c,d = (fields.vars[name] for name in fields.names)
    order_pair = Lattice((0,0,0,0),
                        ((2,1,0,0),(0,1,0,0),(0,0,2,1),(0,0,0,1)),
                        ((1,-1,0,0),(0,2,0,0),(0,0,1,-1),(0,0,0,2)),2)
    p = add(sq(a),scale(sq(b),11),scale(sq(c),-1),scale(sq(d),-11))
    q = scale(add(mul(a,c),scale(mul(b,d),11)),2)
    coords = (add(scale(p,2),scale(q,-1)),add(p,scale(q,2)))
    gauss_grid = readout(fields,coords,4,order_pair,identity_lattice(2),2)

    # Published comparison U=omega,V=1 gives alpha=omega-2 at Z=0.
    control = {"a":1,"b":1,"c":2,"d":0}
    require(order_pair.contains(tuple(control.values())), "comparison coordinates not in order")
    fixture = tuple(fields.evaluate(p,control) for p in coords)
    require(fixture == (12,16), "wrong omega+i comparison")
    reject(lambda: readout(fields,coords,4,identity_lattice(4),
                           identity_lattice(2),2),"readout divisibility fails")
    off_phase = reject(lambda: affine_orbit(ell,seed,matrix(beta),(0,0)),
                       "affine offset is not preserved")
    light = power_mod(beta,r,125)
    require(2*light[0]*light[1]%125 == 33, "published residue control differs")
    return dict(frozen_orbit=dict(seed_mod_10=seed,step_mod_10=step,
                                 coset=asdict(ell),Z_mod_20=8,Z_seed_mod_125=33),
                grid_points=dict(Z=z_grid,alpha=order_grid,ratio_at_16=ratio_dyadic,
                                 ratio_at_5=ratio_five,gaussian=gauss_grid),
                ratio_numer_mod_16=[5,0],ratio_numer_mod_5=[3,3],
                omega_plus_i_comparison=[x//4 for x in fixture],
                wrong_step=off_phase,ratio_integrality_rejected=noninteger)


def certificate_controls():
    # Offset-only test would pass this affine map, but a direction escapes.
    bad_lattice = Lattice((1,4),((5,0),(0,10)),((2,0),(0,1)),10)
    direction = reject(lambda: affine_orbit(bad_lattice,(1,4),((1,0),(1,1)),(0,-1)),
                       "lattice direction escapes")
    bogus = Lattice((0,0),((5,0),(0,10)),((2,0),(0,0)),10)
    bad_cofactor = reject(bogus.verify,"basis and cofactor")
    ring = Ring(("x",))
    x = ring.vars["x"]
    integer_line = identity_lattice(1)
    polynomial = add(sq(x),scale(x,-1))
    points = readout(ring,(polynomial,),2,integer_line,integer_line,2)
    require(ring.evaluate(polynomial,{"x":-1}) == 2, "signed control failed")
    degree = reject(lambda: readout(ring,(sq(x),),2,integer_line,integer_line,1),
                    "bounded-degree")
    return dict(signed_newton_points=points,signed_newton_at_minus_one=1,
                uncovered_direction=direction,bad_cofactor=bad_cofactor,forged_degree=degree)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expect",type=Path)
    args = parser.parse_args()
    receipt = dict(verdict="QUOTIENT_LATTICE_CERTIFICATES_PASS",
                   native=native(),controls=certificate_controls())
    exact = (json.dumps(receipt,sort_keys=True,separators=(",",":"))+"\n").encode()
    if args.expect:
        require(exact == args.expect.read_bytes(),"receipt differs")
    print(exact.decode(),end="")


if __name__ == "__main__":
    main()
