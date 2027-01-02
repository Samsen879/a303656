"""Here: python3 -I -B -S code/rowaudit.py 0 | cmp - code/receipts/rowaudit0.txt"""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from feeaudit import R,tables,floorroot,lg
def combine(a,b):
    return tuple((max if i in (3,4) else sum)((x,y)) for i,(x,y) in enumerate(zip(a,b,strict=True)))
def ratios(l,h,t,k):
    # Printed bounds for (l,h)/2^(t/k), with decimal scale 10^9
    q=10**9
    a=(l*q)**k/(1<<t)
    b=(h*q)**k/(1<<t)
    u=floorroot(int(a),k);v=1+floorroot(int(b),k)
    assert u**k<=a<(u+1)**k and (v-1)**k<=b<v**k
    return u,v
def check(path,fees):
    out={}
    for line in path.read_text().splitlines():
        j,n,t,b,m,g,w,l,h=map(int,line.split())
        assert 23<=j<=42 and 0<n<=t<=m*n and 0<=b<=t and m<=t
        assert 0<g<=w<=g*n and h-l==w and l>=(w<<31) and h<=(w<<32)
        nf,_,lf,hf=fees[j,1]
        assert n==nf and j not in out
        # The lower bound for measured price must be at most (1626) upper.
        assert F(lf,1<<64)<=F(5*h,((1<<j)-1)*(3**10<<32))
        out[j]=(n,t,b,m,g,w,l,h)
    assert set(out)=={j for j,k in fees}
    return out
def run(end=0):
    data={}
    for a,b in ((0,32),(32,256)):
        v=check(R/f'rowsold_{a}_{b}.rows',tables(R/f'oldprice_{a}_{b}.fees'))
        assert not set(v)&set(data)
        data.update(v)
    assert set(data)==set(range(23,39))
    print('23..38 matched rare counts, fees')
    if end:
        assert end in (256,512,1024,2048,4096)
        z={}
        for a in range(128,end,64):
            b=a+64
            raw=check(R/f'rowsrun_{a}_{b}_run.fees.rows',tables(R/f'holdprice_{a}_{b}_run.fees'))
            j=lg(a)+31
            assert set(raw)=={j}
            z[j]=combine(z.get(j,(0,)*8),raw[j])
        assert z[38]==data[38]
        data.update(z)
        print('j38 identical, to block',end)
    print('j n terms F>C maxpairs T/X^(5/6) lo hi T/X^(17/18) lo hi x1e9')
    a=b=alln=allt=0
    for j,(n,t,e,m,g,w,l,h) in sorted(data.items()):
        x=F(l,3**10<<32)
        y=F(h,3**10<<32)
        a0,a1=ratios(x,y,5*j,6)
        b0,b1=ratios(x,y,17*j,18)
        a=max(a,a1);b=max(b,b1)
        alln+=n;allt+=t
        print(j,n,t,e,m,a0,a1,b0,b1)
    print('max up',a,b,'n terms',alln,allt)
if __name__=='__main__':run(int(sys.argv[1]))
