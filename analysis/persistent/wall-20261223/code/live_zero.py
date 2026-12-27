#!/usr/bin/env python3
"""Replay here: python3 -I -B -S code/live_zero.py (C++17, Python stdlib)."""
from collections import defaultdict
from math import gcd,lcm,isqrt
from fractions import Fraction as F
from pathlib import Path
import os
import subprocess as sp
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bridge import BIN,ROOT,RANK_SHA,digest,fk

S=1<<40


def build(cap):
    filename=BIN/"smooth_levels.txt"
    A=[]
    for i in range(20000):
        z=i**1000
        if z>cap**453:
            break
        # Guess, then prove this integer is the first valid window.
        n=round(i**(1000/453))
        while n**453<z:
            n+=1
        while n and (n-1)**453>=z:
            n-=1
        assert n**453>=z and (n==0 or (n-1)**453<z)
        A.append(n)
    assert len(A)**1000>cap**453
    filename.write_text(''.join(str(n)+'\n' for n in A))
    return filename


def prep():
    BIN.mkdir(parents=True,exist_ok=True)
    os.environ.update(TMPDIR=str(BIN))
    ranks=BIN/"ranks.bin"
    names=["live_zero","rare_fibres"]
    if not ranks.exists():
        names.append("prefix_ranks")
    for name in names:
        sp.run(["g++","-O3","-std=c++17","-Wall","-Wextra",ROOT/"code"/(name+".cpp"),
                "-o",BIN/name],check=True,timeout=180)
    if not ranks.exists():
        sp.run([BIN/"prefix_ranks",str(10**9),ranks],check=True,timeout=1800)
    assert digest(ranks)==RANK_SHA
    return ranks


RARE=(5107,462239,3482851,7477303,9792151,38900867,81524647,
      103859419,114908383,140570387,191693647,209222107,263482231,
      399639151,455822011)


def rare():
    labels=[]
    for p in RARE:
        assert fk.is_inert(p)
        h,g=fk.periods(p)
        labels.append(f"{p} {h} {g}\n")
    lines=sp.check_output([BIN/"rare_fibres"],input=''.join(labels),text=True,timeout=3600)
    return verify(lines)


def verify(lines):
    maxima={}
    count=0
    assert len(lines.splitlines())==len(RARE)
    for expected,line in zip(RARE,lines.splitlines()):
        p,h,g,J,D,n,i,m,j=map(int,line.split())
        assert expected==p and (h,g)==fk.periods(p)
        assert gcd(h,g)==J and lcm(h,g)==D
        assert n==len(fk.fibre(p,(0,0),i)) and 0<i<p and 0<j<p
        # Verify a nonzero target for the difference without any parity assumption.
        col={pow(25,b,p) for b in range(g)}
        assert m==sum((pow(9,a,p)-j)%p in col for a in range(h))
        if p==5107:
            assert max(fk.fibre_counts(p,(0,0)))==n
            assert max(fk.fibre_counts(p,(1,0)))==m
        if p==103859419:
            assert p%12==7 and 10**8<p<2*10**8
            assert fk.factorize(p-1)=={2:1,3:1,13:1,359:1,3709:1}
            assert 3709**1000<(10**8)**453
            assert h%3709 and g==3*3709 and n==m==13 and J==3
            assert F(h*n,g*3709)==F(60671,13756681)<F(45,10000)
            assert len(fk.fibre(p,(1,0),-j))==m
        maxima[p]=max(J,n,m)
        count+=D
    assert tuple(maxima)==RARE and count==975482109
    print('rare',count,lines,sep='\n',flush=True)
    receipt=BIN/"rare_max.txt"
    receipt.write_text(lines)
    assert digest(receipt)=="7a5b2382b74dcace334752c010bceececd8c3193354d2880d0e82e06acde1c73"
    return maxima,receipt


def small(maxima):
    # Independent loops over every x in [1,5000]. Re-evaluate gcd matrices
    # directly on a change of membership. No dynamic divisor buckets.
    labels=[]
    for p in fk.inert_primes(7,10000):
        y=max(l**a for l,a in fk.factorize(p-1).items())**1000
        if y>min(p-1,5000)**453:
            continue
        h,g=fk.periods(p)
        d=lcm(h,g)
        J=gcd(h,g)
        q=fk.top_prime(p)
        r=d//q**fk.factorize(d)[q]
        w=min(F(d,max(h,g)),max(F(1),F(1,2)+F(1+isqrt(p),J)))
        if p in maxima:
            w=F(maxima[p],J)
        v=(F(1),F(d,max(h,g)),w)
        weights=[-(-t.numerator*S//(r*t.denominator)) for t in v]
        labels.append((p,y,q,r,weights))
    assert len(labels)==85
    matrix=defaultdict(dict)
    prev=defaultdict(set)
    size=0
    for x in range(1,5001):
        z=x**453
        at=defaultdict(list)
        for p,y,q,r,w in labels:
            if x<p<=2*x and y<=z:
                at[q].append((p,r,w))
        for q,items in at.items():
            for mod in (0,1):
                subset=[(p,r,w) for p,r,w in items if not mod or p%3==1]
                key=(mod,q)
                if not subset or prev[key]==subset:
                    continue
                prev[key]=subset
                for j in range(3):
                    size+=len(subset)**2
                    a=sum(gcd(r,s)*w[j]*v[j] for p,r,w in subset for t,s,v in subset)
                    bucket=matrix[mod+2*j]
                    if q not in bucket or a>bucket[q][0]:
                        bucket[q]=(a,q,x,len(subset))
    assert size==5724
    print('small direct integer pair terms',size,flush=True)
    return matrix


def point_test():
    # At x=1072, q=17, c=10, every active line in this four-label
    # subpanel has invertible coefficients on the top block.
    x,q,c=1072,17,(1,0)
    labels=[p for p in fk.inert_primes(x+1,2*x) if p%3==1 and fk.top_prime(p)==q
            and max(l**a for l,a in fk.factorize(p-1).items())**1000<=x**453]
    assert labels==[1123,1327,1531,2143]
    low=[]
    high=[]
    size=[]
    for p in labels:
        h,g=fk.periods(p)
        assert h%q==g%q==0
        d=lcm(h,g)
        pts=fk.fibre(p,c,0)
        L={(a%(h//q),b%(g//q)) for a,b in pts}
        U={(a%q,b%q) for a,b in pts}
        assert len(L)*len(U)==len(pts)==gcd(h,g) and len(U)==q
        low.append((h//q,g//q,L))
        high.append(U)
        size.append(F(1,d))
    # Exact inclusion-exclusion on the low Cartesian product. Since
    # each projection is small, combine compatible points by CRT.
    def meet(idx):
        if not idx:
            return F(1)
        count=0
        H=lcm(*(low[i][0] for i in idx))
        G=lcm(*(low[i][1] for i in idx))
        def walk(j,path):
            if j==len(idx):
                return 1
            i=idx[j]
            h,g,L=low[i]
            return sum(walk(j+1,path+[(a,b,h,g)]) for a,b in L if
                       all((a-c)%gcd(h,r)==(b-d)%gcd(g,s)==0 for c,d,r,s in path))
        count=walk(0,[])
        return F(count,H*G)
    prob={m:meet([i for i in range(4) if (m>>i)&1]) for m in range(16)}
    mask={m:sum((-1)**((m^k).bit_count())*val for k,val in prob.items()
                if (m&k)==m) for m in range(16)}
    assert sum(mask.values())==1 and min(mask.values())>=0
    union=add=mass=F()
    for m,val in mask.items():
        S0=[high[i] for i in range(4) if (m>>i)&1]
        union+=val*F(len(set().union(*S0)),q*q)**2
        add+=val*F(len(S0),q)**2
        mass+=val*F(len(S0),q)
    assert sum(size)==mass and mass**2<union<add
    assert (mass,union,add)==(F(12244,765765),F(11722423,11286610335),F(13688,13018005))
    print("direct activation",labels,"W",mass,"E union^2",union,"E sum^2",add,flush=True)


def solve(ranks,receipt,maxima):
    for X in (5000,500000000):
        peaks=defaultdict(dict)
        rows=sp.check_output([BIN/"live_zero",str(X),build(X),ranks,receipt],
                             text=True,timeout=1800).splitlines()
        assert rows[0]==("head 618 85 66 297 47" if X==5000 else
                         "head 25424041 5227239 3043768 37209375 8722")
        print(rows[0],flush=True)
        reports={}
        for line in rows[1:]:
            tag,mode,*parts=line.split()
            mode=int(mode)
            data=list(map(int,parts))
            if tag=='bucket':
                assert len(data)==5 and X==5000
                peaks[mode][data[1]]=tuple(data[:4])
                continue
            assert tag=='summary'
            events,updates,steps=data[:3]
            assert len(data)==18 and steps<=events and updates>=events
            if X==500000000:
                assert (events,updates,steps)==((6087536,105359674,4398741) if mode%2
                                                   else (10454478,143827806,7505744))
            whole,medium,late=[data[j:j+5] for j in (3,8,13)]
            assert whole[0]>=medium[0]>=late[0]
            print(line,"peak ratios",*(float(F(v[0],S*S)) for v in (whole,medium,late)),flush=True)
            reports[mode]=whole,medium,late
        assert len(reports)==6
        if X==5000:
            assert peaks==small(maxima)
        else:
            assert not peaks
            whole=[(457832513208062556071040,17,1072,5),
                   (375412462319033584890124,17,1072,4),
                   (1188037474325075332277145307,3709,93077356,523),
                   (1187955480085145006452311736,3709,98240284,284),
                   (1050799926735813022997260,233,285426,41),
                   (941256518987125027694376,23,4486,6)]
            upper=[379,311,983000,983000,870,779]
            late=[72,55,983000,983000,712,499]
            for i in range(6):
                assert tuple(reports[i][0][:4])==whole[i]
                assert 1000*reports[i][0][0]<S*S*upper[i]
                assert 1000*reports[i][2][0]<S*S*late[i]
            for j in (0,1,4,5):
                assert reports[j][0][0]<S*S and reports[j][0][-1]==0


if __name__=="__main__":
    path=prep()
    point_test()
    maxima,receipt=rare()
    solve(path,receipt,maxima)
    print("PASS")
