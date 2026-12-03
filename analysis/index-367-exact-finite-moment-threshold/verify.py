#!/usr/bin/env python3
"""One bounded native control for the exact zero-count moment criterion."""
import argparse
import json
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha1
from itertools import accumulate
from math import isqrt, lcm
from pathlib import Path


def size(X,a,L):
    return (2*X-a)//L-(X-a)//L


def marginal_costs(N,m):
    if m==0:
        return [Fraction(0)]*N
    return [N*N*m*m/((N-j)*(N-j+1)) for j in range(1,N)]


def check():
    X=Fraction(631,4)
    d,q,r=6,5,3
    L=lcm(d,q)
    top=(2*X)//1
    labels=[3**c+5**f for c in range(top.bit_length()) for f in range(top.bit_length())
            if 3**c+5**f<=top]
    lattice=Counter(a*a+b*b for a in range(-isqrt(top),isqrt(top)+1)
                    for b in range(-isqrt(top-a*a),isqrt(top-a*a)+1))
    assert len(labels)==23 and labels.count(28)==2 and lattice[0]==1
    rows=defaultdict(list)
    for n in range(X//1+1,top+1):
        rows[n%L].append(sum(lattice[n-s] for s in labels if s<=n))
    counts={a:len(row) for a,row in rows.items()}
    assert all(N==size(X,a,L) for a,N in counts.items())
    N_r=sum(counts[a] for a in rows if a%d==r)
    assert sum(counts.values())==size(X,0,1)==158 and N_r==size(X,r,d)==27
    means={a:Fraction(sum(row),counts[a]) for a,row in rows.items()}
    B=sum(y*y for row in rows.values() for y in row)
    base=sum(N*means[a]**2 for a,N in counts.items())
    costs=sorted((cost,a,j)
                 for a,N in counts.items() if a%d==r
                 for j,cost in enumerate(marginal_costs(N,means[a]),1))
    totals=list(accumulate((x[0] for x in costs),initial=Fraction(0)))
    cap=max(k for k,cost in enumerate(totals) if base+cost<=B)
    assert B==738900 and base==Fraction(21003863,30)
    assert B-base==Fraction(1163137,30) and cap==4
    assert totals[4]==Fraction(453212,15) and totals[5]==Fraction(595784,15)

    chosen=Counter(a for _,a,_ in costs[:cap])
    for a,k in chosen.items():
        assert sorted(j for _,b,j in costs[:cap] if a==b)==list(range(1,k+1))
    # Sharpness for the available moment data, not for integer representations.
    witness={a:[Fraction(0)]*chosen[a]+[N*means[a]/(N-chosen[a])]*(N-chosen[a])
             for a,N in counts.items()}
    assert sum(y==0 for a,row in witness.items() if a%d==r for y in row)==cap
    assert all(Fraction(sum(row),counts[a])==means[a] for a,row in witness.items())
    assert sum(y*y for row in witness.values() for y in row)==base+totals[4]

    first_index=[(a,counts[a],means[a]) for a in sorted(rows) if a%d==r]
    observed=sum(y==0 for a,row in rows.items() if a%d==r for y in row)
    assert observed==0
    print(f"real X={X}, floor endpoints {(X//1, top)}, counts {(sum(counts.values()),N_r)}")
    print("native exact fibre means",first_index)
    print(f"global raw B={B}, baseline={base}, free budget={B-base}")
    print(f"K=4 cost={totals[4]}, K=5 cost={totals[5]}, cut-off raw B={base+totals[5]}")
    print(f"max zero count from moment data={cap}, observed={observed}; sharp abstract witness verified")


def authenticate(directory):
    data=json.loads(Path(__file__).with_name("ANCHORS.json").read_bytes())
    for p in data["sources"]:
        raw=(directory/p["replay_filename"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==p["git_blob"]


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir",type=Path)
    opts=parser.parse_args()
    if opts.source_dir is not None:
        authenticate(opts.source_dir)
    check()
