from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1
            else "a303656-codex-audit/updates").resolve()
p = root / "wave-295/sources"
wrapper = p / "window.py"
blob = wrapper.read_bytes()
assert sha256(blob).hexdigest() == (
    "91cb94ae6075622c52bdc78a7d2075cabad7348742d8076866ec370fe8a60ffe"
)
raw = blob.decode()

t20 = {
    639: 872745251510, 671: 872902502383,
    703: 873120431226, 735: 873163281470,
}
t24 = dict(zip(range(767, 1568, 32), (
    797649712709, 797685834074, 797972502404, 798173998515,
    798304221440, 798399627521, 798423334454, 798616025752,
    798802220491, 798957791566, 799098410328, 799182636539,
    799200189912, 799431454818, 799586630445, 799727877970,
    799883111135, 799953946228, 799960230788, 800216482669,
    800330504453, 800513196903, 800596890589, 800667788892,
    800756067149, 800940851244,
)))
t24.update({
    943: 798423334454, 960: 798423334454, 966: 798423334454,
    1855: 802102096680, 1887: 802131219569, 1925: 802315982894,
})
t5 = {637: 797075124460, 888: 798285436894, 904: 798364172054}
spec = {
    61: (2**59, 27554, 15092),
    62: (2**60, 32768, 17947),
    63: (18*2**57, 35000, 1000),
}

def ceil(q):
    return -(-q.numerator // q.denominator)

def bh61():
    Z = spec[61][0]
    lo, hi = 0, 10**30
    while lo + 1 < hi:
        m = (lo + hi) // 2
        if m**9 * Z**7 >= 10**270:
            hi = m
        else:
            lo = m
    return ceil(10**24 * (F(21, 10)*F(hi, 10**30) + F(11, Z)))

def cost(n):
    return (n**32).bit_length() - 1

def ct(A, s):
    Z, j3, j5 = spec[s]
    g = {j: F((t20 if j < 24 else t24)[32*j-1], 10**12)
         for j in range(20, 50)}
    g[50] = F(max(t24[cost((Z-1)//2)], t24[cost(j3*j3)],
                  t5[cost(j5*j5)]), 10**12)
    assert g[23] >= max(g[j] for j in range(24, 51))
    C = {}
    for j in range(20, 51):
        end = 23 if j < 24 else 50
        assert all(g[k] >= g[k-1] for k in range(j+1, end+1))
        C[j] = g[j]*A[j] + sum(
            (g[k]-g[k-1])*A[k] for k in range(j+1, end+1)
        )
    assert all(C[j] >= C[j+1] for j in range(20, 50))
    return C

def swap(src, old, new):
    assert src.count(old) == 1, old
    return src.replace(old, new, 1)

def replay(family, earlier=0):
    src = raw
    if family:
        gate = root / "wave-292/window_family.py"
        src = swap(
            src,
            "751e4d6d3ce15c50ea6130bd817b0d1d2fd694ec388924d9ae9c3031b541eb22",
            "e0554461d2ae9f709543a3c8f5cd8ae65e32e2b260c52bef70091f9567039dc3",
        )
        src = swap(src, 'src = src.split("    for bh, expected in ",1)[0]',
                   'src = src.split("    checks={57:",1)[0]')
        lo = src.index('src = edit(src,"    for p,j')
        hi = src.index('src = edit(src,"    ns, nt', lo)
        src = src[:lo] + src[hi:]  # Family source already lifts 5 and 17.
        cases = ((61, *spec[61], bh61()),)
        expected = ((5340073150,), (5190914551,))
    else:
        gate = p / "wave290/window.py"
        cases = ((62, *spec[62], 1458936283), (63, *spec[63], 915887981))
        expected = ((1177345991, 754842677), (1074534816, 684203174))

    lo = src.index("    def cap(x):")
    hi = src.index("        c =", lo)
    src = src[:lo] + '''    tables={t:ct(A,t) for t in spec}
    def cap(x):
        return tables[s][min(50,x.bit_length()-1)]
    ns["cap"]=nt["cap"]=cap
    for (s,Z,j3,j5,B),paid in zip(cases, by_column[col]):
''' + src[hi:]

    if earlier:
        loc = '    ns, nt ="""'
        src = swap(src, loc, '''    a=edit(a,"*2**s","*ell(s)")
    a=edit(a,"2**(s-13)","ell(s)/2**13")
    b=edit(b,"*2**s","*ell(s)")
    b=edit(b,"2**(s-13)","ell(s)/2**13")
''' + loc)
        src = swap(src, 'ns,nt = env["gates"]()',
                   'ns,nt = env["gates"]()\nns["ell"]=nt["ell"]=ell')
        src = swap(src, 'F(693147,10**6)*2**s', 'F(693147,10**6)*ell(s)')
        cases = cases[:1]
        expected = {7: ((1178456566,), (1075549648,)),
                    8: ((1178615477,), (1075694862,))}[earlier]

    keys = ("caps_safe_K42_lt_2_over_3", "caps_finite_K42_lt_277_over_1000")
    assert all(len(row) == len(cases) for row in expected)
    sys.argv = [str(wrapper), str(gate), str(p / "posterior.json")]
    env = dict(__name__="__main__", __file__=str(wrapper), ct=ct,
               cases=cases, spec=spec, by_column=dict(zip(keys, expected)),
               ell=lambda s: F(2**s)*(1-F(earlier, 4096)))
    exec(compile(src, str(wrapper), "exec"), env)

replay(True)
replay(False)
replay(False, 7)
replay(False, 8)
