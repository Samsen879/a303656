#!/usr/bin/env python3
"""Here: python3 -I -B -S code/audit4.py .work/audit4 .work/raydata [code/receipts/audit4.csv]"""
from collections import Counter,defaultdict
from math import gcd
from pathlib import Path
from subprocess import check_call,check_output,DEVNULL
from tempfile import TemporaryDirectory
from struct import iter_unpack
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fk,fac
from rays_check import read


def parse(s):
    head,*lines=s.splitlines()
    assert head.startswith('audit,')
    return list(map(int,head.split(',')[1:])),{int(k):list(map(int,t)) for k,*t in (l.split(',') for l in lines)}


def check(exe,rd):
    for lo,hi in [(20,320),(100,2000),(2000,18000),(1000,50000),(100000,150000),(1990000,2000000)]:
        with TemporaryDirectory(dir='.work') as t:
            path=Path(t)/'rows.bin'
            check_call([rd,str(lo),str(hi),path],stderr=DEVNULL)
            header,tab=parse(check_output([exe,path,str(lo),str(hi)],text=True,stderr=DEVNULL))
            vals=list(iter_unpack('<4I',path.read_bytes()))
        R=defaultdict(lambda:[0]*21);num=0;c=Counter()
        assert vals==sorted([(p,fk.top_prime(p),*fk.periods(p)) for p in fk.inert_primes(7,hi) if p>lo],
                            key=lambda t:(t[1],t[0]))
        for p,q,h,g in vals:
            M=(p-1)//2;D=Cell(h,g).D
            a,b=M//h,M//g;j=p.bit_length()-1
            assert M//D==gcd(a,b)
            J=M//max(h,g)
            c[q]+=1;num+=len(fac(h))+len(fac(g))
            for i in (j,32):
                v=R[i];v[0]+=1;v[1]+=int(h==g);v[2]+=int(D==M)
                if J>v[3]:v[3:5]=[J,p]
                for k,r in enumerate((12,6,4,3)):
                    if J**r>1<<j:
                        index=5+4*k;v[index]+=1;v[index+1]+=int(M==D)
                        v[index+2]+=int((M//D)**r>1<<j);v[index+3]+=int(h==g)
        assert header==[lo,hi,len(vals),len(c),sum(w*w for w in c.values()),num]
        assert tab==dict(R)
        print('PASS',lo,hi,len(vals),num)


def full(csv):
    h,t=parse(Path(csv).read_text())
    r,s,tot,parts=read((Path(csv).parent/'full4.csv').read_text())
    assert h[:2]==[10000000,r] and s==16 and h[2:5]==[sum(x[i] for x in tot.values()) for i in (0,1,3)]
    assert set(t)==set(range(23,33))
    for j in (0,1,2,*range(5,21)):assert t[32][j]==sum(t[k][j] for k in range(23,32))
    assert t[32][3]==max(t[k][3] for k in range(23,32))
    for j,z in t.items():
        p=z[4];assert fk.is_prime(p) and p%4==3
        h0,g0=fk.periods(p)
        assert (p-1)//2//max(h0,g0)==z[3] and (j==32 or p.bit_length()==j+1)
    print(h,t[32])


if __name__=='__main__':
    check(*sys.argv[1:3])
    if len(sys.argv)>3:full(sys.argv[3])
