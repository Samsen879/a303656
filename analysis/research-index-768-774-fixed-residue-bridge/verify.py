#!/usr/bin/env python3
"""Exact next-digit bridge. The enormous original radicals are never expanded."""
from math import gcd, isqrt, prod
from hashlib import sha1
from pathlib import Path
import json
import sys

RESERVE = (103,127,131,151)
P = prod(RESERVE)
G = 72*P**2
R = (P+1)//2
C,U,W = 20186395111860173428050,696150,156026934144900
E = ((C,C),(C-U*(R-1),C-W*R),(C-U*R,C-W*(R-1)))
MARKS = ((64,4,2,512,128),(27,11,11,243,198),
         (103,1,1,103**3,0),(127,11,11,127**3,127**2),
         (131,60,58,131**3,0),(151,27,26,151**3,0))
ACTIVE = (103,131,151)


def deltas(mod):
    q = G*mod
    h,h1,h2 = ((pow(3,a,q)+pow(5,b,q))%q for a,b in E)
    first, r1 = divmod((h-h1)%q, G)
    gap, r2 = divmod((h1-h2)%q, G)
    assert r1 == r2 == 0
    return first, gap


def observe(l,y,mod):
    delta,t = deltas(2*mod)
    x, rem = divmod((t-1-l*l+y*y)%(2*mod),2)
    assert not rem
    j = (delta+t-l*l)%mod
    m = ((x+1)**2-j)%mod
    assert m == (x*x+y*y-delta)%mod
    return x,j,m


def crt(rows):
    rows = tuple(rows)
    mod = prod(q for q,_ in rows)
    return sum(a*(mod//q)*pow(mod//q,-1,q) for q,a in rows)%mod


def clocks():
    l = [(q,x) for q,x,_,_,_ in MARKS]+[(23**2,0)]
    y = [(q,z) for q,_,z,_,_ in MARKS]+[(23**2,0)]
    b = prod(q for q,_ in l)
    return ((b,crt(l),crt(y)),
            (b*47**3,crt(l+[(47**3,2)]),crt(y+[(47**3,1978)])))


def nextcoeff(clock,p):
    b,l,y = clock
    mod = p*p
    x,j,r = observe(l,y,mod)
    assert j%p and j%p == (x+1)**2%p
    assert b%p == r%p == 0 and b%mod
    seq = r//p,(-2*x*l*(b//p))%p,(2*y*(x+1)*(b//p))%p
    assert all(seq)
    for u,v in ((0,0),(1,0),(0,1),(2,-3),(p+3,p-7)):
        assert observe(l+b*u,y+b*v,mod)[2] == p*((seq[0]+seq[1]*u+seq[2]*v)%p)
    return seq


def choose(delta,t,b,ell,eta):
    # The entire old half-open L band. The equality test is exact.
    a = isqrt(t-1+isqrt(4*delta))
    left = a*a-t+1
    ceil_l0 = a + (left<0 or left*left!=4*delta)
    u = 1-((ell-ceil_l0)//b)
    l = ell+b*u

    # Strictly below the first positive root in the physical branch.
    j = delta+t-l*l
    assert j>0
    ymax = isqrt(l*l-1-t-isqrt(4*j)-1)
    v = (ymax-eta)//b
    y = eta+b*v
    assert y>=0
    return l,y,u,v


def run():
    original, refined = clocks()
    assert original == (236531289143232,178906780665668,203254117135490)
    assert refined == (24557388032717775936,5745287388780627716,7830335049914687618)
    for clock, expected, target in (
        (original,((39,8,65),(110,18,26),(74,108,16)),1627832),
        (refined,((80,95,38),(68,99,12),(70,77,17)),909309),
    ):
        b,l,y = clock
        # Short-power guards making the physical inequalities valid at this period.
        k = C-U*R
        assert C>3000 and k>1000 and C-W*R==U and 2*(U+W)<k-1 and 6*k>5*C
        assert 3**1000 > 10**4*b*b*G
        assert 5**1000 > 2*10**6*b*b*3**1000
        assert 243**1000 > 20000*G*125**1000
        assert 25**1000 > 4*10**4*G*b**6*3**1000
        for q,_,_,m,w in MARKS:
            assert G*q%m == 0 and G*observe(l,y,q)[2]%m == w
        assert observe(l,y,64)[2] == 16 and observe(l,y,9)[2]%3 == 2
        assert observe(l,y,23**2)[2] == 262 and observe(l,y,127)[2] == 73
        assert observe(l,y,3)[1] == 2
        rows = tuple(nextcoeff(clock,p) for p in ACTIVE)
        assert rows == expected
        slopes = [-a*pow(c,-1,p)%p for p,(_,a,c) in zip(ACTIVE,rows)]
        offs = [-r*pow(c,-1,p)%p for p,(r,_,c) in zip(ACTIVE,rows)]
        assert crt(zip(ACTIVE,slopes)) == 1732303
        assert crt(zip(ACTIVE,offs)) == target
        print("clock",b,"(constant, L digit, Y digit):",rows,
              "combined slope and intercept",1732303,target)

    b,l,y = refined
    assert G*observe(l,y,47**3)[2]%47**3 == 43*47**2
    assert gcd(G,47*23) == 1
    p = 103
    assert observe(l,y,p**3)[2] % (p*p) == 80*p
    assert observe(l,y+25*b,p**3)[2] == 0
    assert observe(l,y+(25+p)*b,p**3)[2] == 38*p*p
    print("refined 103 digit controls (no physical representative substituted): 1, >=3, 2")
    assert prod(ACTIVE) == 2037443

    # Small exact arithmetic fixture. L0=32 and Y*=12 are genuine equality atoms.
    # The L left endpoint 34 is included. The strict Y cutoff excludes 12.
    assert choose(225,995,2,0,0) == (34,10,17,5)
    print("exact rounding control: L0+B included; first Y root excluded")


if __name__ == "__main__":
    if len(sys.argv)>1:
        pins=json.loads(Path(__file__).with_name("DEPENDENCIES.json").read_text())["sources"]
        for pin,path in zip(pins,sys.argv[1:],strict=True):
            blob=Path(path).read_bytes()
            assert sha1(b"blob "+str(len(blob)).encode()+b"\0"+blob).hexdigest()==pin["git_blob"]
    run()
