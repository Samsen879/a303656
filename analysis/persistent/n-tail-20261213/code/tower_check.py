#!/usr/bin/env python3
"""After the commands in TOWER_DATA.md run python3 -I -B code/tower_check.py .work/tower16.csv .work/tower1718.csv .work/tower19.csv --signed .work/sign14.csv .work/sign17.csv .work/low17.csv"""
from argparse import ArgumentParser
from collections import Counter,defaultdict
import csv
from fractions import Fraction
from math import gcd,isqrt,lcm,prod
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,direct,fac,fk

def checked_factors(n):
    f=fac(n)
    assert prod(p**e for p,e in f.items())==n
    for p,e in f.items():
        assert p>5 and e>=1 and all(p%d for d in range(2,isqrt(p)+1))
    return f

def row(k,Q,g):
    n=3**(k-1)
    a,b,c=1,1,1
    equal=[1,1]
    table=[]
    for p,e in checked_factors(Q).items():
        h,j=fk.order(9,p),fk.order(25,p)
        assert lcm(h,j)==max(h,j)==3*n
        if fk.is_inert(p): assert fk.periods(p)==(h,j)
        r=p**e
        assert all(pow(base,3*n,r)==1 for base in (9,25))
        assert any(pow(base,3*n,p*r)!=1 for base in (9,25))
        x=pow(3,n,r)
        if h==3*n:
            if (x*x-x+1)%r==0:
                a*=r
                if j==h: equal[0]*=r
            else:
                assert (x*x+x+1)%r==0 and p%4==1
                b*=r
                if j==h: equal[1]*=r
        else:
            assert j==3*n and (x*x-1)%r==0
            c*=r
        table.append((k,p,e,h,j,p%4))
    assert a*b*c==Q and prod(equal)==g
    return table,{-1:(a,equal[0]),1:(b,equal[1]),0:(c,1)}

def main(paths,signed):
    last=0
    G=8
    rows=[]
    byk={}
    for path in paths:
        with open(path) as f:
            src=csv.reader(f)
            assert next(src)==["k","H","G","Q","g","big_bits"]
            for line in src:
                k,H,cur,Q,g,bits=map(int,line)
                assert k==last+1 and H==3**k and cur==G*Q and gcd(Q,G)==1
                tab,byk[k]=row(k,Q,g)
                if k<=12:
                    x,y=9**(H//3),25**(H//3)
                    assert gcd(x*x+x+1,y*y+y+1)==g
                    assert gcd(x**3-1,y**3-1)==cur
                    assert bits==(y**3-1).bit_length()
                rows.extend(tab)
                last,G=k,cur
    assert last>0
    sg=defaultdict(dict)
    for path in signed:
        with open(path) as f:
            src=csv.reader(f)
            assert next(src)==["k","sign","C","e","bits"]
            for line in src:
                k,sign,C,e,bits=map(int,line)
                assert sign in (-1,0,1) and k>0 and C>=1 and C%e==0 and e>0 and bits>0
                assert sign not in sg[k]
                sg[k][sign]=(C,e)
                if k<=last: assert (C,e)==byk[k][sign]
                else:
                    part,when=row(k,C,e)
                    assert when[sign]==(C,e)
                    print("signed",k,sign,C,e,part)
    print("direct last",last,"G",G,"signed comparisons",sum(len(sg[k]) for k in sg if k<=last))
    for k in sorted(sg):
        if k<=last: continue
        if set(sg[k])=={-1,1,0}:
            assert k==last+1
            Q=prod(C for C,e in sg[k].values())
            g=prod(e for C,e in sg[k].values())
            assert gcd(Q,G)==1
            tab,where=row(k,Q,g)
            assert where==sg[k]
            rows.extend(tab)
            last,G=k,G*Q
            print("combined k,G,Q,g",k,G,Q,g)
    print("k,p,e,h,g,mod4")
    for t in rows: print(*t,sep=",")
    v=[Cell(h,j) for k,p,e,h,j,r in rows if r==3 and p>10**7]
    fee=direct(Counter(v))
    mass=sum(Fraction(1,x.H) for x in v)
    assert Fraction(4,3)*mass**2==fee
    print("complete levels up to",last,"mass",mass,"fee",fee,"<",(int(fee*10**24)+1),"x 10^-24")

if __name__=="__main__":
    assert __debug__
    ap=ArgumentParser()
    ap.add_argument("direct",nargs="+")
    ap.add_argument("--signed",nargs="*",default=[])
    args=ap.parse_args()
    main(args.direct,args.signed)
