#!/usr/bin/env python3
"""Exact CRT and short-power checks for one interface between #768 and #774."""
from math import gcd, isqrt, prod
from hashlib import sha1
from pathlib import Path
import json
import sys

PRIMES = (103, 127, 131, 151)
P = prod(PRIMES)
G = 72 * P**2
R = (P + 1) // 2
C, U, W = 20186395111860173428050, 696150, 156026934144900
K = C - U * R
LABELS = ((C,C), (K+U,C-W*R), (K,C-W*(R-1)))
M = 64 * 27 * P * 23**2
B = M * 47**3
PANEL = ((64,4,2,512,128),(27,11,11,243,198),
         (103,1,1,103**3,0),(127,11,11,127**3,127**2),
         (131,60,58,131**3,0),(151,27,26,151**3,0))


def labels(mod):
    return tuple((pow(3,a,mod) + pow(5,b,mod)) % mod for a,b in LABELS)


def params(mod):
    h, h1, h2 = labels(G*mod)
    d1, rem_d = divmod((h-h1) % (G*mod), G)
    t, rem_t = divmod((h1-h2) % (G*mod), G)
    assert rem_d == rem_t == 0
    return d1, t


def coordinates(l, y, mod):
    # Doubling the modulus preserves division by 2, including at p=2.
    d1, t = params(2*mod)
    x, rem = divmod((t-1-l*l+y*y) % (2*mod), 2)
    assert rem == 0
    n1 = (x*x + y*y) % mod
    n2 = ((x+1)**2 + l*l) % mod
    assert (n2-n1) % mod == t % mod
    return n1, n2, (n1-d1) % mod


def crt(addrs):
    period = prod(q for q,_ in addrs)
    seed = 0
    for q,a in addrs:
        cofactor = period//q
        seed += a*cofactor*pow(cofactor,-1,q)
    return seed % period


def run():
    assert all(0 <= a <= C and 0 <= b <= C for a,b in LABELS)
    assert LABELS[1][1] == U and LABELS[2][1] == U+W
    assert params(2)[1] == 1
    assert labels(8)[0] == 2 and labels(9)[0] == 1
    assert 47 % 4 == 3 and all(47 % i for i in range(2, isqrt(47)+1))
    assert gcd(G,47*23) == 1
    assert B == 24557388032717775936
    lo = [(q,l) for q,l,_,_,_ in PANEL] + [(23**2,0)]
    yo = [(q,y) for q,_,y,_,_ in PANEL] + [(23**2,0)]
    l = crt(lo + [(47**3,2)])
    ys = tuple(crt(yo + [(47**3,a)]) for a in (4,1978))
    assert (l,*ys) == (5745287388780627716,22360215610694286146,7830335049914687618)
    assert all(a % 2 == 0 for a in (l,*ys))
    assert (l % M, *(y % M for y in ys)) == (178906780665668,203254117135490,203254117135490)
    for y in ys:
        early = ((85,40),(1,122),(15,70),(30,36))
        for q,_,_,mark,want in PANEL:
            assert G*q % mark == 0
            a,b,m = coordinates(l,y,q)
            assert G*m % mark == want
            if q in PRIMES:
                i = PRIMES.index(q)
                assert (G*a % mark,G*b % mark) == tuple(q*q*w for w in early[i])
        assert coordinates(l,y,23**2)[2] == 262

    normalized = tuple(coordinates(l,y,47**3)[2] for y in ys)
    residues = tuple(G*r % 47**3 for r in normalized)
    assert normalized == (68103,86151) and residues == (103635,94987)
    assert residues[0] % 47**2 == 43*47 and residues[1] == 43*47**2

    # Rational size guards for the exact radical rounding in AUDIT.md.
    assert C>3000 and K>1000 and 2*(U+W)<K-1 and 6*K>5*C
    assert 3**1000 > 10**4*B*B*G
    assert 5**1000 > 2*10**6*B*B*3**1000
    assert 243**1000 > 20000*G*125**1000
    assert 25**1000 > 4*10**4*G*B**6*3**1000

    print("common CRT L; Y lifts:", l, *ys, "mod", B)
    print("both retain six literal markers and normalized third residue 262 mod 529")
    print("integer third residues mod 47^3:", *residues, "valuations 1, 2")
    print("strict height guards H < n < 2H for both radical-defined representatives")
    print("odd branch admits no signed factor-pair completion; even branch passes this local test")


if __name__ == "__main__":
    if len(sys.argv)>1:
        # Optional readback of one pinned set of public blobs, passed in ledger order.
        sources = json.loads(Path(__file__).with_name("DEPENDENCIES.json").read_text())["edge"]["sources"]
        for spec,path in zip(sources,sys.argv[1:],strict=True):
            data = Path(path).read_bytes()
            framing = b"blob " + str(len(data)).encode() + b"\0"
            assert sha1(framing+data).hexdigest() == spec["git_blob"], spec["path"]
    run()
