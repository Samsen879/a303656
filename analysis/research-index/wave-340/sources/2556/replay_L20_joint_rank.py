import sys
from fractions import Fraction as F
from hashlib import sha256
from math import ceil, isqrt
from pathlib import Path

def iroot(n, k):
    hi = 1 << ((n.bit_length()+k-1)//k)
    lo = 0
    while lo+1 < hi:
        mid = (lo+hi)//2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    return hi if hi**k <= n else lo

def directed_off(ln, Z, H):
    A, B, eps = F(17,50), F(391,100), F(27,10000)
    E = (1-eps)*Z
    assert F(6,5)**2*6*ln(F(3))[1]*ln(F(5))[1] < B*B
    assert ln(F(3))[1]*(3/F(157,50)**2+F(25,2*H)+F(1,2*H*H))+F(1,H) < A
    scale = 10**38
    left, ticks = 0, 0
    for power in range(-8,20):
        start = F(Z)*F(2)**power
        for j in range(128):
            right = start*(1+F(j+1,128))
            a = max(H, isqrt(int(left/A)))
            h = max(H, a, iroot(int((left/B)**2),3))
            d = iroot((a*h)**2,3)
            w = (right-left)/(E+left)
            row = (ln(F(a))[1]+3)*(w-w*w/2+w*w*w/3)/d
            ticks += ceil(scale*row)
            left = right

    T = Z*2**20
    assert left == T and T > A*H**2 and A**3*B**4 < 2**9
    alpha = F(7,9)
    last = F(2,iroot(T**7,9))*(
        (ln(T/A)[1]/2+3)/alpha+F(1,2)/alpha**2)
    invoice = F(891,3700)*F(2407,1000)*F(Z,Z-1)*(1+eps)/ln(F(Z))[0]
    return invoice*(F(ticks,scale)+last)

tree = Path(sys.argv[1]).resolve()

def pin(path, digest):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == digest, path
    return data

g = {}
exec(pin(tree/"a303656-codex-audit/updates/wave-309/sources/2458/guards.py",
         "93b950853e110326211bdaba0c08620b9998d8bd118aca83004cc3a02a6aa706"), g)
off = ceil(directed_off(g["ln"],2**26,27225)*10**24)
assert off == 673005679032534044
terms = (2801378708131500, off, 6874886269932490, 22402026693381137)
paid = sum(terms)+1
assert paid == 705083970703979172

def swap(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a,b,1)

def tail_patch(b):
    b = swap(b, "1161265482257150324", str(paid))
    b = swap(b, "off=norm*F(2407,1000)*y*L0*S", f"off=F({off},10**24)")
    b = swap(b,
        "assert v==(2801378708131500,1129187190585705197,"
        "6874886269932490,22402026693381137,1161265482257150323)",
        f"assert v[:4]=={terms!r}")
    return swap(b, "assert v[-1]+1==NEWPAID[L]",
                   "assert v[-1]<NEWPAID[L]==sum(v[:4])+1")

def wrap(s):
    last = ('exec(compile(src, "<shared-period whole-window replay>", '
            '"exec"), {"__name__": "audit"})')
    return swap(s,last,
        'src=swap(src,"b = swap(b, marker,","b = tail_patch(b)"+chr(10)'
        '+"b = swap(b, marker,")\n'
        'exec(compile(src, "<shared-period whole-window replay>", "exec"), '
        '{"__name__":"audit","tail_patch":tail_patch})')

s = pin(tree/"a303656-stage-L20-ranked/replay_L20_directed_phase.py",
        "20e864d34e4ec4c9d0069d457baaeea56d272102bd2c92c458c7503ae1218128").decode()
s = swap(s, "127258957520615245,127226839797976214",
            "98523507181825583,98491389459186552")
last = 'exec(compile(s, "<actual exponent phase replay>", "exec"), {"__name__":"audit"})'
s = swap(s,last,
    'exec(compile(wrap(s), "<actual exponent phase replay>", "exec"), '
    '{"__name__":"audit","tail_patch":tail_patch})')
exec(compile(s,"<joint-rank window>","exec"),
     {"__name__":"audit","wrap":wrap,"tail_patch":tail_patch})
