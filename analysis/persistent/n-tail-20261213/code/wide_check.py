#!/usr/bin/env python3
"""Here: python3 -I -B -S code/wide_check.py .work/wide code/receipts/wide.txt code/receipts/fbasis.txt"""
from pathlib import Path
from fractions import Fraction as F
import sys
from tempfile import TemporaryDirectory
from struct import pack
from subprocess import check_output
from math import lcm,gcd
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac

def row(vals,c):
    counts=Counter(q for p,q,h,g in vals)
    v=max(counts.values())
    k=min(q for q in counts if counts[q]==v)
    rm=[]
    for p,q,h,g in vals:
        l=p.bit_length()-1
        D=lcm(h,g)
        m=l*c//D
        e=D*m*(m+1)//2
        rm.append((m,l,(l*l<<64)//D,m*l,e,(1<<64)//p,
                   (gcd((p-1)//2,3)<<64)//p,(gcd((p-1)//2,15)<<64)//p,e*(84+38*m)))
    r=list(zip(*rm))
    return [len(vals),min(r[0]),max(r[0])]+[sum(z) for z in r[1:-1]]+[v,k,sum(r[-1])]

def decode(s):
    return {x.split()[0]:list(map(int,x.split()[1:])) for x in s.splitlines()}

def check(exe):
    for j,(a,b) in enumerate([(6,1000),(1000,9600),(400000,450000),(2000000,2100000),(10000000,10100000)]):
        V=[]
        for p in fk.inert_primes(a+1,b):
            h=fk.order(9,p);g=fk.order(25,p);q=max(fac(lcm(h,g)))
            V.append((p,q,h,g))
        W=[v for v in V if v[1]**2>v[0]]
        G=[v for v in W if v[2]%v[1]==0 and v[3]%v[1]==0]
        R=[v for v in G if v[1]**2>4*(1<<(v[0].bit_length()-1))]
        t=11900000000 if j else 1111
        with TemporaryDirectory(dir=".work") as td:
            path=Path(td,'input')
            path.write_bytes(b''.join(pack('<IIII',*v) for v in sorted(V,key=lambda a:(a[1],a[0]))))
            d=decode(check_output([exe,str(path),str(t)],text=True))
            expected={a:row(z,c) for a,z,c in zip(('all','free','both','wide'),(V,W,G,R),(9810000000,t,t,t)) if z}
            assert d==expected
        print(a,b,len(V),len(W),len(G),len(R),'PASS')

def table(path,basis=None):
    d=decode(Path(path).read_text())
    V=F((6*10**12)**2,2*32*47)
    h=10**9
    if basis:
        bits=int(Path(basis).read_text().splitlines()[-1].split()[1])
        assert bits+15<=717741500
    for name,r in d.items():
        n,m,M,l,energy,w,total,A,B,C,count,q,loss=r
        ratio=(V*h-total*h-loss)/((h+2)*V)
        assert ratio>F(1,100)
        assert 38*3800+80+10**9<1000200000
        nosync=[];syn=[]
        for k in range(1,5):
            rem=w-k*594361875000-1000200000
            nosync.append(max(0,(rem+l-1)//l))
            syn.append(max(0,(rem+717741500-1)//717741500))
            assert 25**(k-1)<=2**14
        assert max(syn)<=3800
        print(name,'rank>',int(ratio*1000000),'/10^6','base',nosync,
              'lattice' if basis else 'provisional',syn,'harmonic x 10^9',
              [t*10**9//(1<<64) for t in (A,B,C)])
    assert d['all'][0]==48780228 and d['free'][0]==33908047 and d['both'][0]==33907654
    assert d['wide'][0]==31533363

if __name__=='__main__':
    check(sys.argv[1])
    table(*sys.argv[2:])
