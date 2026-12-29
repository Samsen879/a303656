"""Here: python3 -I -B -S code/crosspeaks.py 256 | cmp - code/receipts/crosspeaks256.txt"""
import sys
from fractions import Fraction as F
from math import ceil
from pathlib import Path
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nearhalf import prime_check
from diagcheck import entry,inflate
from feeaudit import R,old,tables,sum4
from charged import floorroot
def peaks(n):
    assert n in (128,256,512,1024,2048,4096)
    bills=old();candidates=defaultdict(list);count=0
    for i in range(256,n,64):
        for k,v in tables(R/f'holdprice_{i}_{i+64}_run.fees').items():
            bills[k]=sum4(bills.get(k,(0,0,0,0)),v)
    i=0
    while i<n:
        k=max(16,2*i)
        for line in (R/f'crosssum_{i}_{k}.grid.groups').read_text().splitlines():
            j,s,a,w,lo,hi,u,p=map(int,line.split())
            candidates[j].append((u,s,a,w,lo,hi,p))
        i=k
    print('j p C D q h g 16Gamma Mshare_lo_hi oldcharge_lo_hi, shares x1e6')
    for j,v in sorted(candidates.items()):
        n0,_,l,b=bills[j,3]
        assert len(v)==4 and n0==sum(x[2] for x in v)
        u,s,_,_,_,_,p=max(v)
        prime_check(p)
        q,h,g,d,c,_,G=entry(p)
        assert p>>j==1 and (G>16)==(s%2==1)
        assert c**6>1<<j or 10000*(c*c*d*d//(h*g))**2>p//2
        k=c*G
        # Peak of the upward-rounded per-edge contribution, group totals rounded separately.
        assert u%k==0 and u>k
        L=sum(x[4] for x in v);H=sum(x[5] for x in v)
        low=(u-k)*10**6//H;high=ceil(F(u*10**6,L))
        r=d
        while r%q==0:r//=q
        scale=1<<64
        y=F(21**3*d**3*scale**3,10**3*(h*g)**2)
        w=floorroot(y.numerator//y.denominator,3)
        assert w**3<=y<(w+1)**3
        z=5*inflate(r)*F(4,3) if q<=31 else 5*inflate(r)
        a0=int(10**6*z*max(scale,w)/(d*b))
        a1=ceil(10**6*z*max(scale,w+1)/(d*l))
        print(j,p,c,d,q,h,g,G,low,high,a0,a1)
        count+=n0
    print('PASS',len(candidates),count)
if __name__=='__main__':peaks(int(sys.argv[1]))
