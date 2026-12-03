#!/usr/bin/env python3
"""A native #213 Pell transfer using the checked coefficientwise phase rules."""
import argparse
import ast
from fractions import Fraction
from hashlib import sha256
import json
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
KERNEL = "b37dac214c1febf70e7d9fbe3228f8660efcecd285870b68444d0d3b0c7d98c1"
SOURCE = {
    "213-verify_nine.py": "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06",
    "184-h91_gate.py": "ff055ebbddf79e7a7fa2b19b29f7c73d888f1fbf2ae2f184dbafb832b101dde0",
    "1434-base_plane_verify.py": "c2bb20cafe56260538ed6d7effed32f68f7f690e59ef4a0a9559c0f12a7cd67c",
}
if sha256((HERE / "inductive_menu.py").read_bytes()).hexdigest() != KERNEL:
    raise ValueError("wrong coefficientwise kernel bytes")
from inductive_menu import Ring, Rejected, add, mul, require, scale

RING = Ring(("y", "w", "j", "kappa", "h"))
Y, W, J, KAPPA, H = (RING.vars[name] for name in RING.names)
ONE = RING.one
DELTA = 250
LABELS = ((1, 2), (3, 0))
OFFSET, SHIFT = 13, 28


def sq(p):
    return mul(p, p)


def norm(p, q):
    return add(sq(p), scale(sq(q), -DELTA))


def neg(p):
    return scale(p, -1)


def expression(node, env):
    """Read only the algebra needed for the source coordinate expression."""
    if isinstance(node, ast.Name) and node.id in env:
        return env[node.id]
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return scale(ONE, node.value)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return neg(expression(node.operand, env))
    if isinstance(node, ast.BinOp):
        left = expression(node.left, env)
        if isinstance(node.op, ast.Pow):
            degree = ast.literal_eval(node.right)
            require(type(degree) is int and degree >= 0, "unsupported exponent")
            return RING.power(left, degree)
        right = expression(node.right, env)
        if isinstance(node.op, ast.Add):
            return add(left, right)
        if isinstance(node.op, ast.Sub):
            return add(left, neg(right))
        if isinstance(node.op, ast.Mult):
            return mul(left, right)
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
            and node.func.id == "Q" and len(node.args) == 2 and not node.keywords):
        return scale(ONE, Fraction(*(ast.literal_eval(arg) for arg in node.args)))
    raise Rejected("unexpected source expression")


def binding(body, shape):
    matches = [node.value for node in body if isinstance(node, ast.Assign)
               and len(node.targets) == 1
               and ast.dump(node.targets[0]) == ast.dump(ast.parse(shape, mode="eval").body)
               .replace("ctx=Load()", "ctx=Store()")]
    require(len(matches) == 1, f"missing or repeated source binding {shape}")
    return matches[0]


def definition(tree, name):
    matches = [node for node in tree.body if isinstance(node, ast.FunctionDef)
               and node.name == name]
    require(len(matches) == 1, f"unexpected source function {name}")
    return matches[0]


def sources():
    parsed = {}
    for name, digest in SOURCE.items():
        src = (HERE / "source" / name).read_bytes()
        require(sha256(src).hexdigest() == digest, f"wrong source bytes: {name}")
        parsed[name] = ast.parse(src)
    return parsed


def original_coords(original):
    fn = definition(original, "coordinates")
    env = {"y": Y, "w": W}
    for names, target in (("z", "z"), ("U", "U"), ("V", "V")):
        env[target] = expression(binding(fn.body, names), env)
    cd = binding(fn.body, "C,D")
    require(isinstance(cd, ast.Tuple) and len(cd.elts) == 2, "wrong Gaussian factors")
    env["C"], env["D"] = (expression(p, env) for p in cd.elts)
    returned, = (node.value for node in fn.body if isinstance(node, ast.Return))
    require(isinstance(returned, ast.Dict), "missing source labels")
    entries = {ast.literal_eval(key): value for key, value in zip(
               returned.keys, returned.values, strict=True)}
    pair = entries[OFFSET]
    require(isinstance(pair, ast.Tuple) and len(pair.elts) == 2, "wrong source coordinate pair")
    crt_loop, = (node for node in original.body if isinstance(node, ast.For)
                 and ast.unparse(node.target) == "(c, d, p, r, N)")
    quartic = expression(binding(crt_loop.body, "f"), {"z": env["z"]})
    return tuple(expression(p, env) for p in pair.elts), quartic


def reconstruct(original, frozen):
    rows = ast.literal_eval(binding(original.body, "ROWS"))
    r, m = ast.literal_eval(binding(original.body, "R,M"))
    for _, _, _, r1, m1 in rows:
        common = gcd(m, m1)
        require((r1 - r) % common == 0, "incompatible original CRT row")
        quotient = m1 // common
        digit = (r1 - r) // common * pow(m // common, -1, quotient) % quotient
        r = (r + m * digit) % (m * quotient)
        m *= quotient
    require(0 < r < m, "wrong native index base")
    require([r, m] == [ast.literal_eval(binding(frozen.body, n)) for n in ("R", "M")],
            "reconstructed CRT changed the frozen orbit")
    step_node = binding(definition(frozen, "pell").body, "a,b")
    identity, beta = (ast.literal_eval(e) for e in step_node.elts)
    require(identity == (1, 0) and beta[0]**2 - DELTA*beta[1]**2 == 1, "wrong Pell unit")
    original_pair = binding(definition(original, "power").body, "a,b").elts[1]
    require(tuple(ast.literal_eval(term.left) for term in original_pair.elts) == beta,
            "old and frozen Pell bases disagree")
    return r, m, beta


def power_mod(beta, exponent, modulus):
    left, right = (1, 0), beta
    def product(u, v):
        a, b = u
        c, d = v
        return (a*c + DELTA*b*d) % modulus, (a*d + b*c) % modulus
    while exponent:
        if exponent % 2:
            left = product(left, right)
        exponent //= 2
        right = product(right, right)
    return left


def exact_monic_division(dividend, divisor, index):
    """Propose an exact multiplier. The verifier separately multiplies it back."""
    lead = max(divisor, key=lambda m: m[index])
    degree = lead[index]
    require(divisor[lead] == 1 and sum(lead) == degree and
            sum(m[index] == degree for m in divisor) == 1, "nonmonic divisor")
    quotient = {}
    while dividend:
        top = max(dividend, key=lambda m: (m[index], m))
        require(top[index] >= degree, "remainder in proposed proof")
        monomial = tuple(a-b for a,b in zip(top,lead,strict=True))
        term = {monomial: dividend[top]}
        quotient = add(quotient, term)
        dividend = add(dividend, neg(mul(term, divisor)))
    return quotient


def encode(poly):
    out = []
    for monomial, coefficient in sorted(poly.items()):
        require(int(coefficient) == coefficient, "noninteger certificate coefficient")
        out.append([int(coefficient), {n: e for n, e in
                    zip(RING.names, monomial, strict=True) if e}])
    return out


def sumsq(a, b):
    return add(sq(a), sq(b))


def symbolic(raw, t):
    seed_link = add(Y, scale(ONE, -1), scale(J, -25))
    pell = add(norm(Y, W), neg(ONE))
    G = add(ONE, scale(KAPPA, 25))
    step_pell = add(norm(G, H), neg(ONE))
    step = {**RING.vars,
            "y": add(mul(G,Y), scale(mul(H,W),DELTA)),
            "w": add(mul(H,Y), mul(G,W)),
            "j": add(mul(G,J), KAPPA, scale(mul(H,W),DELTA//25))}
    ties = (
        (pell, add(mul(norm(G,H),pell), step_pell)),
        (seed_link, mul(G,seed_link)),
        (step_pell, step_pell),
    )
    for inv, combination in ties:
        require(RING.substitute(inv, step) == combination, "Pell transport identity failed")

    half_source = add(t, scale(ONE, OFFSET))
    source = scale(half_source, 2)
    target = add(source, scale(ONE, SHIFT))
    at_link = {**RING.vars, "y": add(ONE, scale(J,25))}
    u, v = (RING.substitute(p, at_link) for p in raw)
    require(all(int(c) == c for p in (u,v) for c in p.values()),
            "original coordinates are not integer polynomials in the quotient")
    u, v = ({m: int(c) for m, c in p.items()} for p in (u,v))
    a, b = add(u, neg(v)), add(u,v)

    first = scale(add(half_source, neg(sumsq(*raw))), 625)
    second = scale(add(sumsq(*raw), neg(sumsq(u,v))), 625)
    alpha = exact_monic_division(first, pell, 0)
    gamma = exact_monic_division(second, seed_link, 0)
    proof = [encode(scale(alpha, 2)), encode(scale(gamma, 2)), []]
    return (pell, seed_link, step_pell), target, (a, b), proof


def verify_labelled_goal(invariants, target, witnesses, proof, labels):
    require(labels == LABELS, "missing, altered or reordered original shift-28 label")
    for c, d in labels:
        literal = 3**c + 5**d
        require(literal == SHIFT, "original label changes the shift")
        error = scale(add(target, neg(sumsq(*witnesses)), scale(ONE, -literal)), 625)
        require(error == RING.combination(invariants, proof),
                "cleared original readout identity failed")


def expect_reject(action, fragment):
    try:
        action()
    except Rejected as err:
        require(fragment in str(err), f"unexpected rejection: {err}")
        return str(err)
    raise Rejected("invalid transfer accepted")


def build():
    s = sources()
    original = s["213-verify_nine.py"]
    gate = s["184-h91_gate.py"]
    r, m, beta = reconstruct(original, s["1434-base_plane_verify.py"])
    a_mask = ast.literal_eval(binding(gate.body, "A"))
    shifts = ast.literal_eval(binding(gate.body, "T"))
    require(OFFSET in a_mask and SHIFT//2 in shifts and 0 <= 2*OFFSET <= 58
            and 2 <= 2*OFFSET+SHIFT <= 92, "wrong native source or target window")
    literal_labels = tuple((c,d) for c in range(4) for d in range(3)
                           if 3**c + 5**d == SHIFT)
    require(3**4 > SHIFT and 5**3 > SHIFT and literal_labels == LABELS,
            "incorrect original label inventory")

    # These residues attest the quotient seed and the frozen step.
    seed25 = power_mod(beta, r, 25)
    step25 = power_mod(beta, m, 25)
    require(seed25[0] == step25[0] == 1, "Pell quotient guard failed")
    invariants, target, coords, proof = symbolic(*original_coords(original))
    verify_labelled_goal(invariants, target, coords, proof, LABELS)

    # One native boundary reflection. Norm-one alone does not preserve the quotient.
    wrong_seed = power_mod(beta, r+1, 25)
    require(wrong_seed[0] == 24, "off-phase extraction disagrees")
    U = (9+16*wrong_seed[0]) % 25
    V = (-12+12*wrong_seed[0]) % 25
    wrong_numerators = ((2*U-3*V)%25, (3*U+2*V)%25)
    require(wrong_numerators == (8,6), "off-phase source coordinates lost their obstruction")

    # Independent finite readout of the two native sides after quotient recovery.
    p = 97
    controls = []
    for exponent in (r, r+m):
        y, w = power_mod(beta, exponent, 25*p)
        j, remainder = divmod(y-1, 25)
        require(remainder == 0, "nonintegral residue recovered on frozen orbit")
        state = {"y": y, "w": w, "j": j}
        Z = 2*y*w
        n = 2*(500*Z**4+180*Z**2)+54
        u, v = -60*w*w+1+16*j, 80*w*w+12*j
        C, D = 200*w*w+2, -100*w*w+3
        half_0, half_1 = u*C-v*D, u*D+v*C
        expected = ((half_0-half_1)%p, (half_0+half_1)%p)
        actual = tuple(RING.evaluate(poly,state)%p for poly in coords)
        require(expected == actual and (sum(x*x for x in actual)+SHIFT)%p == n%p,
                "native residue control failed")
        controls.append(dict(target_mod_97=n%p, coordinates_mod_97=actual))

    return dict(verdict="ORIGINAL_SELECTED_H91_FAMILY", source="2(t+13)", target="2t+54",
                labels=LABELS, R=str(r), M=str(m), beta=beta,
                seed_mod_25=seed25, step_mod_25=step25,
                off_phase_mod_25=wrong_seed, off_phase_numerators_mod_25=wrong_numerators,
                modular_controls=controls, transport_identities=3, cleared_readout_proof=proof,
                omitted_label=expect_reject(lambda: verify_labelled_goal(
                    invariants,target,coords,proof,LABELS[:1]), "original shift-28 label"),
                altered_label=expect_reject(lambda: verify_labelled_goal(
                    invariants,target,coords,proof,((1,2),(3,1))), "original shift-28 label"),
                cleared_coefficient=expect_reject(lambda: verify_labelled_goal(
                    invariants,target,coords,[proof[0]+[[1,{}]],proof[1],proof[2]],LABELS),
                    "cleared original readout identity"))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--expect", type=Path)
    opts = ap.parse_args()
    body = (json.dumps(build(), sort_keys=True, separators=(",",":")) + "\n").encode()
    if opts.expect:
        require(opts.expect.read_bytes() == body, "native transfer receipt differs")
    print(body.decode(), end="")


if __name__ == "__main__":
    main()
