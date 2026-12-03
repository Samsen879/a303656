#!/usr/bin/env python3
"""Exact arithmetic for the #374/#1554 budget obstruction. No label scan."""
import argparse
import json
from fractions import Fraction as F
from hashlib import sha1
from pathlib import Path


def check():
    D_log2=10*2**257
    critical_log2_X=32*D_log2-32*433
    assert critical_log2_X==320*2**257-13856
    assert critical_log2_X<2**266
    # On the asserted range ln(X)^2 < 2^532, whereas the
    # normalized shifted-error bill is strictly above 2^532.
    gap=D_log2-F(critical_log2_X,32)
    assert gap==433 and 10**30>2**99 and gap+99==532
    assert F(4*4**2,2040**2)<1
    assert 12*F(7,10)<9 and F(4096,216)-1>17
    caps=(F(224885250841757,10**18),F(227577731963248,10**18))
    assert all(0<c<F(1,1000) for c in caps)
    # For N_r >= 18, ceil(c*N_r) < (1/1000+1/18)N_r < N_r/4.
    assert F(1,1000)+F(1,18)<F(1,4)
    assert F(2**77+1) < critical_log2_X
    assert 32*(D_log2+100+361)-critical_log2_X==28608
    print("log2 X ceiling: 320*2^257-13856")
    print(f"shift term exponent gap at ceiling: {gap}+99={gap+99}")
    print(f"normalized critical moment: < ln(X)^2 < 2^{2*266}")
    print("caps and certified fibre allocation verified")
    print("#1554 symbolic K's first guard exceeds this ceiling by 28608")

    # Literal nonintegral control, A=2^(2^77), X=A+1/2.
    # A=216*b+a. The enormous A and b are not materialized.
    assert pow(2,18,27)==1
    mod27=pow(2,pow(2,77,18),27)
    a=next(x for x in range(0,216,8) if x%27==mod27)
    r=(23,71,131,179)
    tails=[(2*a+1-j)//216-(F(a,1)+F(1,2)-j)//216 for j in r]
    assert (a, tails) == (184,[1,1,1,0])
    print(f"fractional control: A mod 216={a}, N=A+1")
    print("slice index increments over floor(A/216)",list(zip(r,tails)))


def authenticate(directory):
    d=json.loads(Path(__file__).with_name("ANCHORS.json").read_bytes())
    for pin in d["sources"]:
        raw=(directory/pin["replay_filename"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==pin["git_blob"]


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir",type=Path)
    opts=parser.parse_args()
    if opts.source_dir is not None:
        authenticate(opts.source_dir)
    check()
