#!/usr/bin/env python3
"""Coefficient and original-coordinate tests for native q=4, alpha=10, chart 9->10."""
from ast import literal_eval
from hashlib import sha1
from pathlib import Path
from types import ModuleType
import sys

P = 11
MOD = P**4
TANGENT = ((1, 0, 0, 0, 0), (0, 10, 1, 0, 0),
           (0, 5, 0, 1, 0), (0, 5, 0, 0, 1))
E = (0, 1, 0, 0, 0)
ZERO = (0,)*5
COLS = (*TANGENT, tuple(P*x for x in E))
SHIFT = (0, -1, 0, 0)
PINS = {
    ".r12_plane_certificate/sources/q4_tenth.py": "d364deb3af34236164eca773568058f852dbd481",
    ".r12_plane_certificate/sources/q4_eleventh.py": "d4ac96fef5bae21f6859baa7f8d4d4130c8af485",
    "a303656-codex-audit/evidence/693/base/replay.py": "4c57415427658f58be4efb616a771a3ba3ca55af",
    "a303656-codex-audit/evidence/693/base/sixth121.py": "d688269f0d8f7d6806c74eb3afaa5960020d36df",
    "a303656-codex-audit/evidence/693/base/frozen/ramified.py": "02c01b7acf71a29916fcf21407b3e48e46b1e25f",
    "a303656-codex-audit/evidence/693/base/frozen/final_cpp_canonical.json": "bdabf88c71afebf15d5d1afe687163e7bb321a13",
    "a303656-codex-audit/evidence/693/input-345": "52fcfbed273e6c644e9a56e38ca04c03d4725c99",
}

def unit(n, i):
    return tuple(int(j == i) for j in range(n))

def add(a, b, k=1):
    return tuple(x+k*y for x, y in zip(a, b))

def scalars(values, mod):
    return tuple(x % mod for x in values)

def mul(A, B):
    out = {}
    for a, x in A.items():
        for b, y in B.items():
            c = add(a, b)
            out[c] = (out.get(c, 0)+x*y) % MOD
    return {a:x for a,x in out.items() if x}

def in_coordinates(poly, origin, cols=COLS):
    """Substitute an affine coordinate map componentwise over Z/p^4."""
    factors = [{a:c for a,c in zip((ZERO, *(unit(5,i) for i in range(5))), row) if c}
               for row in zip(origin, *cols)]
    n = len(next(iter(poly.values())))
    out = [{} for _ in range(n)]
    for monomial, coefficients in poly.items():
        term = {ZERO:1}
        for factor, exponent in zip(factors, monomial):
            for _ in range(exponent):
                term = mul(term, factor)
        for a, multiplier in term.items():
            for row, c in enumerate(coefficients):
                dest = out[row]
                dest[a] = (dest.get(a, 0)+multiplier*c) % MOD
    return [{a:c for a,c in row.items() if c} for row in out]

def subtract(R, L):
    out = {a:(R.get(a,0)-L.get(a,0))%P for a in R.keys()|L.keys()}
    return {a:c for a,c in out.items() if c}

def divided(poly,power):
    scale = P**power
    assert all(c % scale == 0 for c in poly.values())
    return {a:c//scale%P for a,c in poly.items() if c//scale%P}

def eval_poly(poly, values):
    total = 0
    for a,c in poly.items():
        for x,e in zip(values,a):
            c = c*pow(x,e,P)%P
        total += c
    return total%P

def lift_coordinates(y0, w, eta=0):
    y = y0
    for d,k in zip(TANGENT,w):
        y = add(y,d,k)
    return add(y,E,P*eta)

def stages(root):
    sources = {}
    for path, expected in PINS.items():
        raw = (root/path).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == expected, path
        sources[path] = raw.decode()
    base = root/"a303656-codex-audit/evidence/693/base"
    frozen = base/"frozen"
    sys.path[:0] = [str(base),str(frozen)]
    sys.argv = ["q4_tenth.py", str(frozen)]
    tenth = ModuleType("q4_tenth")
    sys.modules[tenth.__name__] = tenth
    env = {}
    for level, ns in ((10,tenth.__dict__), (11,env)):
        name = f".r12_plane_certificate/sources/q4_{'tenth' if level==10 else 'eleventh'}.py"
        head, sep, _ = sources[name].partition("\nlines=")
        assert sep
        exec(compile(head,name,"exec"),ns)

    r, F = env["r"], env["F"]
    X = scalars(r.shift(env["x1"],env["T"].right,
                  r.shift(env["A"],[env["B"],env["C"]],(10,1)),P),P**2)
    ledger = sources["a303656-codex-audit/evidence/693/input-345"]
    rows = [literal_eval(line.removeprefix("parent ")) for line in ledger.splitlines()]
    assert (4,10,1,X,11,12*P**35) in rows

    native = env["compiler"](F,X,11)
    G = env["packet5"](lambda t:r.divide(native(t)[0],P**4),7,P**7)
    A,W = env["coarse"]({a:scalars(v,P**2) for a,v in G.items() if sum(a)<=2},
                        {a:scalars(v,P**4) for a,v in G.items() if sum(a)<=3})
    charts = {}
    for j in (9,10):
        t = tuple(r.shift(A,W,(j,9)))
        H, ids, restore = env["stage11"](G,t)
        assert tuple(ids) == (14,15,28,29,30,31)
        direct = env["literal_graph"](native,t)
        def original(y, restore=restore, direct=direct):
            f,x = direct(y)
            assert native(restore(y)) == (f,x)
            assert x[0] == 1 and scalars(x,P**2) == X
            return x
        charts[j] = (t,H,original)
    return charts,F

def main(root):
    charts,F = stages(root)
    t9,H9,original9 = charts[9]
    t10,H10,original10 = charts[10]
    assert t9 == (841,1347,73,1336,124,9,9)
    assert t10 == (878,1414,76,1401,130,10,9)
    Y9,Y10 = (0,4,0,0,0),(0,2,0,0,0)
    L = in_coordinates(H9,Y9)
    R = in_coordinates(H10,lift_coordinates(Y10,SHIFT))
    assert all(not k[-1] for idx in (1,2) for k in divided(L[idx],1 if idx==1 else 3))
    assert divided(L[1],1) == divided(R[1],1) != {}
    r28 = divided(L[2],3)
    assert r28 == divided(R[2],3) and len(r28) == 31 and max(map(sum,r28)) == 3
    for idx in (3,4,5):
        assert divided(L[idx],3) == divided(R[idx],3) == {}

    M = {a[:4]+(0,):v for a,v in divided(L[0],1).items() if a[-1]}
    assert all(a[-1] <= 1 for a in divided(L[0],1))
    assert M == {ZERO:8,unit(5,0):2,unit(5,1):2,unit(5,2):4,unit(5,3):9}
    Delta = subtract(divided(R[0],1),divided(L[0],1))
    assert Delta == {ZERO:1,unit(5,0):7,unit(5,1):10,unit(5,2):7,unit(5,3):5}
    assert eval_poly(M,(7,0,0,0,0)) == 0 and eval_poly(Delta,(7,0,0,0,0)) == 6

    w = (10,1,0,0)
    wp = add(w,SHIFT)
    assert eval_poly(divided(L[1],1),(*w,0)) == 0
    assert eval_poly(r28,(*w,0)) == 7
    assert eval_poly(M,(*w,0)) == 8 and eval_poly(Delta,(*w,0)) == 4
    # Check both tangent directions on this carry-7 branch by coefficient substitution.
    low_branch_cols = ((3,6,1,0,0),(5,7,0,1,0),ZERO,ZERO,ZERO)
    for poly, constant in ((divided(L[1],1),0),(r28,7),(M,8),(Delta,4)):
        branch = in_coordinates({a:(v,) for a,v in poly.items()},(*w,0),low_branch_cols)[0]
        assert divided(branch,0) == ({ZERO:constant} if constant else {})

    off = (7,0,0,0)
    for origin, point, vec, expected in ((Y9,off,original9,3),(Y10,scalars(add(off,SHIFT),P),original10,9)):
        f = F(vec(lift_coordinates(origin,point)),P**9)
        assert f == tuple((expected if i==14 else 2 if i==15 else 0)*P**8 for i in range(33))

    y9 = lift_coordinates(Y9,w,3)
    y10 = lift_coordinates(Y10,wp,8)
    assert F(original9(y9),P**9) == F(original10(y10),P**9) == (0,)*33
    wrong_eta = original10(lift_coordinates(Y10,wp,3))
    assert F(wrong_eta,P**9) == tuple(4*P**8 if i==14 else 0 for i in range(33))

    lift9, lift10 = (857,10277,1024,0,0), (626,7350,726,0,0)
    assert scalars(lift9,P) == scalars(y9,P) and scalars(lift10,P) == scalars(y10,P)
    native9,native10 = original9(lift9),original10(lift10)
    carry = tuple(7*P**10 if i==28 else 0 for i in range(33))
    assert F(native9,P**11) == F(native10,P**11) == carry
    keep_later_digits = add(add(lift9,y10),y9,-1)
    assert keep_later_digits == (857,10320,1023,0,0)
    bad = original10(keep_later_digits)
    assert F(bad,P**10) == tuple(8*P**9 if i in (14,15) else 0 for i in range(33))

    # The first genuinely free tangent digit, (3,6,1,0), preserves both
    # good carriers when independently restored. A fixed literal x shift fails.
    tangent9,tangent10 = (244,10100,1008,1,0), (860,4753,468,1,0)
    low = scalars(add(w,(3,6,1,0)),P)
    lowp = add(low,SHIFT)
    assert tuple(tangent9[i]%P for i in (0,2,3,4)) == low
    assert tuple(tangent10[i]%P for i in (0,2,3,4)) == lowp
    src_var,dst_var = original9(tangent9),original10(tangent10)
    assert F(src_var,P**11) == F(dst_var,P**11) == carry
    original_shift = add(native10,native9,-1)
    literal = add(src_var,original_shift)
    assert F(literal,P**5) == (0,)*33
    assert F(literal,P**6)[3] == 9*P**5

    print("PASS row15 and 31-term row28 coefficient transport")
    print("PASS row14 Delta=(1,7,10,7,5), slope=(8,2,2,4,9); M=0 obstruction")
    print("PASS paired carry 7 on the full low tangent plane; native eta 3 -> 8")
    print("PASS retaining later digits leaves rows14,15 each 8*11^9 modulo 11^10")
    print("PASS fixed original-coordinate shift fails at first tangent digit; row3=9*11^5")

if __name__=="__main__":
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit("usage: python3 -I -B verify.py STAGED_ROOT")
    main(Path(sys.argv[1]).resolve())
