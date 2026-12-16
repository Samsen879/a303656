#!/usr/bin/env python3
"""Replay from here: python3 -I -B -S code/res_check.py .work/rays4"""
from collections import defaultdict
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from struct import pack
from subprocess import check_output,DEVNULL
from tempfile import TemporaryDirectory
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fk,fac,fee,band
from direct import cut
from rays_check import read,category,proposed2,trans


def main(exe):
    rows=[]
    for x in (2000000000,3000000000,3999960000):
        for p in range(x+3,x+40000,4):
            if not fk.is_prime(p):continue
            c=Cell(*fk.periods(p))
            if c.D>300001 and p>cut(c.ell,fac(c.D)[c.ell]):rows.append((p,c.ell,c.h,c.g))
    print('real records',len(rows))
    # This formal record explicitly takes the root beyond 120 bits.
    r=3**18
    T=5*r
    assert 2**120<r*r*2**64<2**122
    rows.append((2*T+1,5,T,T))
    rows.sort(key=lambda t:(t[1],t[0]))
    expect=defaultdict(lambda:[0,F(),0,0])
    groups=defaultdict(list)
    D=2**130
    for p,q,h,g in rows:
        x=Cell(h,g)
        for y in groups[q]+[x]:
            k=band(q),category(x,y),int(trans(x,y))
            b=expect[k]
            m=1 if x is y else 2
            b[0]+=m;b[1]+=m*fee(x,y)
            a=proposed2(x,y)*D*D
            v=isqrt(a.numerator//a.denominator)
            b[2]+=m*v;b[3]+=m*(v+1)
        groups[q].append(x)
    with TemporaryDirectory(dir='.work') as folder:
        path=Path(folder)/'test.bin'
        path.write_bytes(b''.join(pack('<4I',*r) for r in rows))
        for cutoff in [1,16,100000]:
            upper,k,labels,got=read(check_output([exe,str(path),'4000000000',str(cutoff)],text=True,stderr=DEVNULL))
            assert (upper,k)==(4000000000,cutoff)
            assert sum(z[0] for z in labels.values())==len(rows)
            assert sum(z[1] for z in labels.values())==len(groups)
            for i,(n,l,u,a,b) in got.items():
                m,c,e,f=expect[i]
                assert n==m and l<=c<=u and D*a<=e<=f<=D*b
            print(cutoff,len(rows),len(groups),sum(len(l)**2 for l in groups.values()),'PASS')
if __name__=='__main__':main(sys.argv[1])
