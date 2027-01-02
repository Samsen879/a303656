"""Here: python3 -I -B -S code/crosssum.py 0 16"""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
from math import isqrt,ceil
import sys
R=Path(__file__).resolve().parent/'receipts'
def floor_sqrt(t):
    return isqrt(t.numerator//t.denominator)
def verify(rows):
    # (2022), W is scaled by 16 and y, Wy by another 2^16.
    H=sum(x**4 for a,x,z in rows)
    TL=sum(x*z for a,x,z in rows)
    TU=sum(x*(z+a) for a,x,z in rows)
    U=max(F(z+a,x**3) for a,x,z in rows)
    L=min(F(z,x**3) for a,x,z in rows)
    assert L*H<=TL<TU<=U*H
    low=F(TL**3,H<<64)
    high=U*TU**2/(1<<64)
    assert 0<low<high and high/low<F(100001,100000)
    return low,high
def check(a,b):
    groups=defaultdict(dict)
    name=f'.work/crosssum_{a}_{b}'
    for line in Path(name+'.grid').read_text().splitlines():
        j,c,A,x,z=map(int,line.split())
        assert c not in groups[j] and min(c,A,x,z)>0
        groups[j][c]=(A,x,z)
    classes=defaultdict(dict)
    for line in Path(name+'.grid.groups').read_text().splitlines():
        j,s,n,w,l,h,z,p=map(int,line.split())
        assert s not in classes[j] and s in range(4) and n*16<=w and 0<=l<=h<=l+w
        assert (w==z==p==h==n==0) or (0<z<=h<=z*n and p>>j==1 and p%4==3)
        classes[j][s]=(n,w,l,h)
    expect=a;parts=0;tot=0;count=0;windows=[]
    print('j n C D Gamma>1 Mlo Mhi N2lo N2hi M/N2lo_x1000 gain_ppm N2/X^(3/2)_up_x1e9')
    for line in Path(name+'.stat').read_text().splitlines():
        kind,*t=line.split()
        if kind=='part':
            s,e,n,k=map(int,t)
            assert expect==s<e<=b and 0<k<=n
            if s>=256:
                assert sum(int(r.split()[2]) for r in (R/f'holdout_{s}_{e}_run.txt').read_text().splitlines()
                    if r.startswith('block '))==n
                assert int((R/f'holdprice_{s}_{e}_run.fees').read_text().splitlines()[3].split()[2])==k
            expect=e;parts+=1;tot+=n;count+=k
            continue
        assert kind=='window'
        j,n,S,T,I,over,c,d,dc,w,AA,BB,ml,mh,a0,ca,b0,db=map(int,t)
        assert n==S+T-I and 0<=I<=min(S,T) and 0<=over<=n
        assert 1<=c<=n and 0<=dc<=min(n-d,d) and (dc>0)==(d<n)
        cell=classes.pop(j)
        assert len(cell)==4
        assert tuple(map(sum,zip(*cell.values())))==(n,w,ml,mh)
        assert cell[1][0]+cell[3][0]==over
        assert cell[2][0]+cell[3][0]==n-d+dc
        rows=groups.pop(j)
        assert len(rows)==c and rows[ca][0]==a0==max(z[0] for z in rows.values())
        assert w==sum(z[0] for z in rows.values()) and AA==sum(z[0]**2 for z in rows.values())
        assert b0*b0<=BB<=w*b0 and db>1
        assert 0<ml<=mh<=ml+w and ml*ml<=AA*BB<<24
        low,high=verify(rows.values())
        assert high*(1<<16)*c*d>=w**4 and low*(1<<40)<=mh*mh
        nl=floor_sqrt(low);nh=floor_sqrt(high)+1
        assert nh<<20<ml
        gain=(10**6*(ml-(nh<<20)))//ml
        assert 0<gain<10**6
        rel=floor_sqrt(high*10**18/(1<<(3*j)))+1
        print(j,n,c,d,over,ml>>20,ceil(F(mh,1<<20)),nl,nh,ml*1000//(nh<<20),gain,rel)
        count-=n;windows.append(j)
    assert not classes and not groups and count==0 and expect==b
    assert windows==list(range(a.bit_length()+30 if a else 23,(b-1).bit_length()+31))
    if a==128 and b==256:
        assert sum(int((R/f'holdprice_{i}_{i+64}_run.fees').read_text().splitlines()[3].split()[2])
                   for i in (128,192))==n
    print('PASS',a,b,parts,tot,len(windows))
if __name__=='__main__':check(*map(int,sys.argv[1:]))
