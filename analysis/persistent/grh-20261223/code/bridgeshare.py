"""Here: python3 -I -B -S code/bridgeshare.py 12 sieve | cmp - code/receipts/bridgeshare12_sieve.txt"""
from collections import defaultdict
from fractions import Fraction as F
from math import isqrt,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mixplan import grid,piunit,N,priceP,high,root,append,original,A,Hvec,sp,ranges,Z,cert
from paidmix import front,cuts
u=10**12
def up(x):
    assert x>=0
    v=x*10**48
    m=isqrt(v.numerator//v.denominator)
    return F(m+(m*m<v),10**24)
def select(sig,method,slices):
    key='_'.join([str(sig),method]+(['-'.join(map(str,slices))] if slices else []))
    lines=iter((root/f'mixplan{key}.txt').read_text().splitlines())
    test=(root/f'mixcheck{key}.txt').read_text().splitlines()
    first=next(lines)
    assert first==test[0] and test[-1]=='PASS'
    late=high(method)
    assert first.split()==['prefix',str(sig),'high',str(late),'slices',*map(str,slices)]
    early=priceP(sig,slices,False) or front(sig)
    assert cuts[:24]==ranges[:24] and [cuts[i] for i in (0,2,3,8,14,20,23)]==[3,37,101,1001,9974,100001,300001]
    print(key,'x1e12 col m whole D outside low other high mid1 mid2 mid3',flush=True)
    for c in range(4):
        g=grid([0,1,0,2][c])
        for m in range(4):
            rec=next(lines).split()
            assert rec[:4]==['result',str(c),str(m),'x1e12']
            paid,oldnorm,oldfree,count=map(int,rec[4:])
            R=defaultdict(F)
            src=early[c]
            assert not src[1]
            original(R,sig,c,[[F(0)]*20+t[20:] for t in early])
            append(R,'R',(31,),F(late,u)**2)
            cross=up(R.pop(('A',(0,))))
            assert cross==F(38860,10**9)
            fixed=A+F('.000369633')+F('.000652790895')+F('.000192225784')+F(1,10**15)+F(1,10**24)+F(g.late,Z)
            H=[F(0)]*52
            if m:
                H,tail=Hvec(m)
                fixed+=tail
                for k,t in enumerate(H[20:],20):append(R,'H',sp(ranges[k],ranges[k+1]),t*t)
            mass=0
            for j in range(count):
                flag,v,bits,*plan=next(lines).split()
                assert flag=='plan' and int(v)>0
                mass+=int(v)
                charge,rows=g.get((tuple(int(x)-20 for x in plan),tuple(map(int,bits))))
                z=F(int(v),piunit)
                fixed+=z*charge/Z
                assert rows[0][0]==(0,)
                cross+=z*up(F(rows[0][1],Z))
                for ids,w in rows[1:]:
                    assert 0 not in ids
                    append(R,'T'+str(j),ids,z*z*w/Z)
            assert fixed*u<=paid and mass==piunit
            piv={}
            for d in sorted(set(d for d,s in R)):
                key,d1,*v=next(lines).split()
                assert key=='weights' and d1==d and len(v)==N
                for i,x in enumerate(v):
                    if any(d==e and i in s for e,s in R):piv[d,i]=int(x)
            x=up(cert(R,piv))
            w=[up(src[0])+up(H[0]**2+H[1]**2),F(0)]+[up(src[k])+H[k]for k in range(2,20)]
            def group(a,b):return up(sum(t*t for t in w[a:b]))
            good=[group(0,3),group(3,20),x,group(3,8),group(8,14),group(14,20)]
            print(c,m,oldfree,*(ceil(t*u)for t in [fixed,cross,*good]),flush=True)
    assert not list(lines)
if __name__=='__main__':select(int(sys.argv[1]),sys.argv[2],list(map(int,sys.argv[3:])))
