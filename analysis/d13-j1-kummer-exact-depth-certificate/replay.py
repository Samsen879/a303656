#!/usr/bin/env python3
"""Exact component depth certificates for the D13 Kummer quotient."""
from argparse import ArgumentParser
from hashlib import sha256
from itertools import chain
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

NATIVE = "D13_j9_mixed1268081_sparse_work/"
PINS = {
    NATIVE + "stocks.json": "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
    NATIVE + "order-caps.zip": "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957",
    NATIVE + "handoff.json": "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65",
    NATIVE + "scope-replay.py": "811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7",
    "D13_j9_951473_two_gates/replay.py": "12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b",
    "d13-p3-order17-pub/check_high_s.py": "095cb357bc933ebe89730c878403c598211d5d782b8e7cebf204896c89840950",
    "d13-j1-forced-cofactor-support/replay.py": "c445b197cbeb2b5aeb2cdaea6a4fb693c964055e9e3f1fc58b182c6c9173d949",
    "d13-j1-kummer-joint-support/receipt.json": "648f4b27a0991cf208cabce00546b75dcf2b4afa602f93c4812caf990bee9eae",
    "d13-j1-joined-floor-square/replay.py": "c7421a3aba0bb1d576bccf077d257f26b117511f602914583e3af1ee023d69e2",
}
P = (3,) + (0,)*16  # X^17 = 3, low coefficients first
Q = 290232266016971801777
LOW = 149873
LEVEL = 4


def require(ok, why):
    if not ok:
        raise ValueError(why)


def pin(root, name):
    data = (root/name).read_bytes()
    require(sha256(data).hexdigest() == PINS[name], f"wrong input {name}")
    return data


def numhash(x):
    return sha256(format(x, "x").encode()).hexdigest()


def dump(raw):
    return dumps(raw, sort_keys=True, separators=(",", ":")) + "\n"


def eye(d):
    return [[int(i == j) for j in range(d)] for i in range(d)]


def product(a, b):
    cols = list(zip(*b, strict=True))
    return [[sum(x*y for x, y in zip(row, col, strict=True))
             for col in cols] for row in a]


def det(matrix):
    a = [row[:] for row in matrix]
    d = len(a)
    prev, sign = 1, 1
    for k in range(d-1):
        pivot = next((i for i in range(k, d) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        s = a[k][k]
        for i in range(k+1, d):
            for j in range(k+1, d):
                a[i][j], r = divmod(a[i][j]*s-a[i][k]*a[k][j], prev)
                require(r == 0, "Bareiss exact division")
            a[i][k] = 0
        prev = s
    return sign*a[-1][-1]


def multiplication(f, relation):
    d = len(relation)
    x = list(f) + [0]*(d-len(f))
    while len(x) > d:
        top = x.pop()
        for i, k in enumerate(relation, len(x)-d):
            x[i] += top*k
    columns = []
    for _ in range(d):
        columns.append(x)
        x = [(x[i-1] if i else 0)+x[-1]*relation[i] for i in range(d)]
    return [list(col) for col in zip(*columns, strict=True)]


def presentation(f, g, relation):
    return [x+y for x,y in zip(multiplication(f,relation),
                                multiplication(g,relation),strict=True)]


def trim_support(f, g, m, relation):
    # Each determinant is a multiple of a prime with a common factor.
    # A unit norm after this test is enough to remove any prime at any depth.
    support = gcd(m, det(multiplication(f, relation)),
                  det(multiplication(g, relation)))
    return gcd(m, pow(support, m.bit_length(), m))


def bezout(a, b):
    x, y, u, v = 1, 0, 0, 1
    while b:
        q, r = divmod(a,b)
        a,b = b,r
        x,u = u,x-q*u
        y,v = v,y-q*v
    return a,x,y


def primitive_pivot(a,m):
    z = gcd(a,m)
    n = m//z
    u = pow(a//z,-1,n)
    missing = m//gcd(m,pow(n,m.bit_length(),m))
    u += n*((1-u)*pow(n,-1,missing)%missing)
    require(gcd(u,m) == 1 and (u*a-z)%m == 0, "bad unit pivot")
    return z,u


def generate(c,m):
    """Diagonalize over Z/m by modular invertible row and column moves."""
    d,n = len(c),len(c[0])
    a = [[x%m for x in row] for row in c]
    u,v = eye(d),eye(n)

    def pair_rows(i,j,x,y,z,t):
        for matrix in (a,u):
            r,s = matrix[i],matrix[j]
            matrix[i] = [(x*b+y*c)%m for b,c in zip(r,s,strict=True)]
            matrix[j] = [(z*b+t*c)%m for b,c in zip(r,s,strict=True)]

    def pair_cols(i,j,x,y,z,t):
        for matrix in (a,v):
            for row in matrix:
                b,c = row[i],row[j]
                row[i],row[j] = (x*b+y*c)%m,(z*b+t*c)%m

    diag = [m]*d
    for k in range(d):
        first = next(((i,j) for i in range(k,d) for j in range(k,n)
                      if a[i][j]),None)
        if first is None:
            break
        i,j = first
        if i != k:
            pair_rows(k,i,0,1,1,0)
        if j != k:
            pair_cols(k,j,0,1,1,0)
        g,t = primitive_pivot(a[k][k],m)
        for matrix in (a,u):
            matrix[k] = [t*x%m for x in matrix[k]]
        while True:
            for i in range(k+1,d):
                b = a[i][k]
                z,x,y = bezout(g,b)
                pair_rows(k,i,x,y,-b//z,g//z)
                g = z
            for j in range(k+1,n):
                b = a[k][j]
                if b%g:
                    z,x,y = bezout(g,b)
                    pair_cols(k,j,x,y,-b//z,g//z)
                    g = z
                    break
                if b:
                    pair_cols(k,j,1,0,-b//g,1)
            else:
                bad = next((i for i in range(k+1,d)
                            if any(x%g for x in a[i][k+1:])),None)
                if bad is None:
                    break
                pair_rows(k,bad,1,1,0,1)
        diag[k] = g
    return [diag,u,[row[:d] for row in v]]


def check(c, m, cert):
    s, u, w = cert
    d, n = len(c), len(c[0])
    require(len(s) == len(u) == d and len(w) == n and
            all(len(row) == d for row in chain(u, w)) and
            all(type(a) is int for a in chain(s, chain.from_iterable(u),
                                            chain.from_iterable(w))),
            "invalid certificate shapes or entries")
    require(all(x > 0 and m%x == 0 for x in s) and
            all(y%x == 0 for x, y in zip(s, s[1:])) and gcd(det(u),m) == 1,
            "invalid Smith factors or left matrix")
    y = []
    for divisor, row in zip(s, product(u, c), strict=True):
        qr = [divmod(x, divisor) for x in row]
        require(all(r == 0 for _, r in qr), "forward lattice containment failed")
        y.append([q for q, _ in qr])
    require(all((x-t)%(m//s[i]) == 0 for i,(row,target) in
                enumerate(zip(product(y,w),eye(d),strict=True))
                for x,t in zip(row,target,strict=True)),
            "reverse modular lattice containment failed")
    return s


def value(f, x, mod):
    result = 0
    for c in reversed(f):
        result = (result*x+c)%mod
    return result


def pad(f, d):
    return list(f)+[0]*(d-len(f))


def combination(f, g, t, m, d):
    h = [a+t*b for a, b in zip(pad(f, d), pad(g, d), strict=True)]
    h[0] += t*t*m
    return h


def norm_fold(f, g, m, relation, capped):
    d = len(relation)
    rs = m**d
    cutoff, extra = (2*d, m) if capped else (d, 0)
    for t in range(cutoff+1):
        rs = gcd(rs, det(multiplication(combination(f,g,t,extra,d), relation)))
    return rs


def lift_power(a, j, constant, p, h):
    power = p
    for _ in range(1, h):
        nxt = power*p
        delta = (pow(a, j, nxt)-constant)//power
        a = (a-power*delta*pow(j*pow(a, j-1, p), -1, p))%nxt
        power = nxt
    require(pow(a, j, power) == constant % power, "bad lifted root")
    return a


def val(n, p, cap):
    ans = 0
    while ans < cap and n%p == 0:
        n //= p
        ans += 1
    return ans


def mul_xplus1(f):
    return [x+y for x,y in zip([0]+f, f+[0], strict=True)]


def crt_poly(f, g, m, n, d):
    q = pow(m, -1, n)
    return [a+m*((b-a)*q%n) for a,b in zip(pad(f,d),pad(g,d),strict=True)]


def make_cases(prev, stock):
    root = prev["short_control"]["coefficients"]
    a = prev["forced_cofactor_lane"]
    require(a["first"] <= Q <= a["last"] and Q%a["D"] == a["r"] and
            gcd(stock,Q*LOW) == 1, "wrong independent control support")
    alpha = 50226894634259603586
    z = 225908324158226494373
    mod = Q**(LEVEL+3)
    a1 = lift_power(alpha,17,3,Q,LEVEL+3)
    z1 = lift_power(z,17,1,Q,LEVEL+3)
    slots = [a1*pow(z1,j,mod)%mod for j in range(17)]
    require(len({a%Q for a in slots}) == 17 and
            all(pow(a,17,mod) == 3 for a in slots), "bad split slots")
    a1,b1 = slots[:2]
    modq, modlow = Q**LEVEL, LOW**3
    two = lambda a,b: [a*b, -a-b, 1]
    shallow = two(a1+Q,b1+Q)
    deep = [-a1-Q*Q,1]
    overflow = two(a1+Q**6,b1+Q**6)
    disjoint = ([-a1-Q,1],[-b1-Q,1])
    mix = (crt_poly(shallow, [LOW**3, LOW**3], modq, modlow, 17),
           crt_poly(mul_xplus1(shallow), [2*LOW**2, LOW**2], modq, modlow, 17))
    # P=X*(X-1)*(X^2-2) at p=3. Two linear components or one quadratic.
    return {
        "genuine_stock_short": (root, mul_xplus1(root), stock, P, (), None),
        "split_two_shallow": (shallow, mul_xplus1(shallow), modq, P, (Q,), slots),
        "split_one_deep": (deep, mul_xplus1(deep), modq, P, (Q,), slots),
        "split_overflow": (overflow, mul_xplus1(overflow), modq, P, (Q,), slots),
        "split_disjoint": (*disjoint, modq, P, (Q,), slots),
        "mixed_split_and_inert": (*mix, modq*modlow*stock, P, (Q, LOW), slots),
        "mixed_degrees": ([0,-1,1], [0,-1,1], 3**2, (0,-2,2,1), (3,), None),
        "mixed_degrees_adverse": ([-2,0,1], [-2,0,1], 3**2, (0,-2,2,1), (3,), None),
    }


def native(root, prev, stock):
    for name in PINS:
        pin(root, name)
    nr = run_path(str(root/"D13_j9_951473_two_gates/replay.py"))
    fr = run_path(str(root/"d13-j1-forced-cofactor-support/replay.py"))
    ga = run_path(str(root/"d13-j1-joined-floor-square/replay.py"))
    high = run_path(str(root/"d13-p3-order17-pub/check_high_s.py"))
    base = root/NATIVE
    dep = run_path(str(base/"scope-replay.py"))
    data = nr["receiver"](base, dep)
    g,H,N,A,C,tags = data
    handoff = loads(pin(root, NATIVE+"handoff.json"))
    E = handoff["denominator"]*633313
    EL,EU = handoff["e_inclusive"]
    L,U,r,d = prev["native_lane"]
    require(tags == [1694572635,337744603] and handoff["receiver_U_tag"] == tags[0]
            and numhash(N) == handoff["original_N_sha256"] and N%E == 0
            and (N//E)%stock == 0 and [EL,EU] == prev["literal_height"]
            and prev["j"] == prev["state"] == 1 and prev["key"] == [633313,17]
            and prev["signed_keys_open"] == 44 and d == 4744224 and r%289 == 188
            and EL <= E*L <= E*U <= EU and L%d == U%d == r
            and (E*L)%32 == (E*U)%32 == 17 and g*N > 13*H*EU*EU
            and (g*N-13*H*EL*EL)**2 < C*EL*EL
            and pow(3,2584,stock) == stock-1
            and all(gcd(pow(3,5168//p,stock)-1,stock) == 1 for p in (2,17,19)),
            "wrong native range, phase, or exact stock")
    fr["certify_prime"](Q, (3000017,100105483))
    fr["certify_prime"](LOW, (17,19,29))
    require(pow(3,2584,LOW) == LOW-1 and pow(3,(LOW-1)//17,LOW) != 1
            and all(pow(3,5168//p,LOW) != 1 for p in (2,17,19)),
            "bad raw inert order control")
    proj = fr["validate_native_projection"](data,E,(L,U,r,d),stock,ga)
    require(dump(proj) == dump(prev["native_projection"]), "native projected prime changed")

    # Actual, in-height integer e,k from a different original signed phase.
    raw = pin(root, NATIVE+"order-caps.zip")
    _,axis,bridge = high["unpack"](raw)
    aa,gg,N0,cc = high["receiver"](axis)
    lit = high["ADVERSE_E"]
    k,rem = divmod(N,lit)
    ends = [int(x,16) for x in bridge["bridge"]]
    lo = high["k_floor_ceil"](ends[0], C, g, N0)[1]
    hi = high["k_floor_ceil"](ends[1], C, g, N0)[0]
    T = g*k-13*H*lit
    vals = [C-T*T,C+52*A-T*T]
    require((aa,gg,N0,cc) == (A,g,H*N,C) and (EL,EU) == (-(-N//hi),N//lo)
            and rem == 0 and EL <= lit <= EU and lo <= k <= hi
            and lit%96 == 17 and 0 < T and 0 < vals[0] < vals[1]
            and vals[0]%243 == 81
            and all(isqrt(v)**2 < v < (isqrt(v)+1)**2 for v in vals),
            "wrong literal in-height negative control")
    return dict(receiver=tags[0], anchors=tags, height=[EL,EU], band=[L,U,r,d],
                E=E, projected=proj,
                genuine_divisor=dict(e=lit, N_mod_e=0, phase=2, tag=17,
                    k_sha256=numhash(k), exact_lower_upper_squares=[False,False],
                    radicand_sha256=[numhash(v) for v in vals]),
                signed_keys_open=44)


def run(root, old=None):
    prev = loads(pin(root,"d13-j1-kummer-joint-support/receipt.json"))
    stock = int(dict(loads(pin(root,NATIVE+"stocks.json")))[31], 16)
    require(numhash(stock) == prev["stock_sha256"] and stock.bit_length() == 3635,
            "wrong genuine owner-31 stock")
    native_result = native(root,prev,stock)
    cases = make_cases(prev,stock)
    records, proofs = {}, {}
    if old is not None:
        require(set(old) == set(cases)-{"genuine_stock_short"}, "wrong certificate menu")
    for name,(f,g,m,relation,primes,slots) in cases.items():
        d = len(relation)
        sub = trim_support(f,g,m,relation)
        if name == "genuine_stock_short":
            require(sub == 1 and det(multiplication(f,relation)) == 97*Q,
                    "actual stock result changed")
            records[name] = dict(stock_gcd=1, all_invariants_one=True)
            continue
        c = presentation([x%sub for x in f],[x%sub for x in g],relation)
        proof = generate(c,sub) if old is None else old[name]
        factors = check(c,sub,proof)
        proofs[name] = proof
        record = {"valuations": {str(p): [val(z,p,val(m,p,m.bit_length()))
                                          for z in factors] for p in primes}}
        require(prod(p**max(record["valuations"][str(p)]) for p in primes) == factors[-1],
                "unexpected remaining support")
        uneven = gcd(m,pow(factors[-1]//factors[0],m.bit_length(),m))
        expected = prod(p**val(m,p,m.bit_length()) for p in primes
                        if max(record["valuations"][str(p)]) != min(record["valuations"][str(p)]))
        require(uneven == expected, "uneven-depth support differs")
        record["uneven_support"] = uneven
        if slots is not None:
            h = val(m,Q,m.bit_length())
            mm = Q**h
            levels = [min(val(value(f,a,mm),Q,h),val(value(g,a,mm),Q,h)) for a in slots]
            require(sorted(levels) == record["valuations"][str(Q)],
                    "independent Hensel reconstruction disagrees")
            record["split_slots"] = [[i,n] for i,n in enumerate(levels) if n]
        if name.startswith("split_"):
            record["raw_norm_depth"] = val(norm_fold(f,g,m,relation,False),Q,d*LEVEL)
            record["capped_norm_depth"] = val(norm_fold(f,g,m,relation,True),Q,d*LEVEL)
            require(record["capped_norm_depth"] == sum(record["valuations"][str(Q)]),
                    "capped norm volume disagrees")
        if name == "split_one_deep":
            bumped = [list(row) for row in proof[2]]
            bumped[0][0] += 1
            try:
                check(c,sub,[proof[0],proof[1],bumped])
            except ValueError:
                record["counterfeit_right_inverse_rejected"] = True
            else:
                raise ValueError("counterfeit right inverse passed")
        records[name] = record
    depths = lambda name: records[name]["valuations"][str(Q)]
    require(depths("split_two_shallow") == [0]*15+[1,1]
            and depths("split_one_deep") == [0]*16+[2]
            and depths("split_overflow") == [0]*15+[4,4]
            and depths("split_disjoint") == [0]*17
            and records["split_two_shallow"]["capped_norm_depth"] ==
                records["split_one_deep"]["capped_norm_depth"] == 2
            and records["split_overflow"]["raw_norm_depth"] == 12
            and depths("mixed_split_and_inert") == [0]*15+[1,1]
            and records["mixed_split_and_inert"]["valuations"][str(LOW)] == [2]*17,
            "split/inert or norm ambiguity changed")
    for name in ("mixed_degrees","mixed_degrees_adverse"):
        f,g,mod,rel,_,_ = cases[name]
        n = sum((x**4-value(rel,x,mod))%mod == 0 and value(f,x,mod) == value(g,x,mod) == 0
                for x in range(mod))
        require(records[name]["valuations"]["3"] == [0,0,2,2] and
                n == 2*int(name == "mixed_degrees"), "wrong mixed-degree scalar root control")
        records[name]["scalar_roots_mod9"] = n
    return dict(stock_sha256=numhash(stock), native=native_result, cases=records),proofs


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("dependencies", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--generate", type=Path)
    mode.add_argument("--verify", type=Path)
    args = parser.parse_args()
    old = loads(args.verify.read_bytes()) if args.verify else None
    receipt, proofs = run(args.dependencies.resolve(), old)
    if args.generate:
        with args.generate.open("x") as handle:
            handle.write(dump(proofs))
    print(dump(receipt), end="")


if __name__ == "__main__":
    main()
