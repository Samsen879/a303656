"""Here: python3 -I -B -S code/scalecheck.py | cmp - code/receipts/scalecheck.txt"""
from math import ceil,prod,isqrt,lcm,gcd
from collections import Counter
from fractions import Fraction as F
import csv
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import fk
R=Path(__file__).resolve().parent/'receipts'
grid=10**30
def up(x,k):
    # k-th root by integral Newton iteration.
    n=(grid**k*x.numerator)//x.denominator
    z=1<<((n.bit_length()+k-1)//k)
    while True:
        t=((k-1)*z+n//z**(k-1))//k
        if t>=z:break
        z=t
    assert z**k<=n<(z+1)**k
    return F(z+1,grid)
def solve(p,j):
    # Obtain H by optimization over arbitrary subsets of the prime list.
    # At every cost keep only the least product of an earlier subset.
    levels={(0,0):1}
    for r in p:
        for (i,k),y in list(levels.items()):
            if y*r>=2**512:continue
            ij=(i+int(r<32),k+int(r>=32))
            levels[ij]=min(levels.get(ij,2**512),y*r)
    v=[F(0)]*512
    for (i,k),y in levels.items():
        # Remove the final prime from the inflation and insert kappa.
        H=F(4,3)**i*(1<<max(0,k-1))
        if k:H=max(H,min(F(4,3)**10,F(4,3)**i*2**k))
        z=y.bit_length()-1
        v[z]=max(H,v[z])
    for z in range(1,512):v[z]=max(v[z],v[z-1])
    a=F(5,64*511)
    b=F(0);c=F(0)
    for z in range(18,512):
        y=2**z;w=5*v[z]/y
        b+=w*isqrt(y>>18)
        d=F(y,1<<(j//2))
        f=min(up(F(y**4),5),d*(d+128))
        c+=w*f/z
    return a,b+F(1,2**179),c+F(1,2**34)
def verify():
    a=(R/'ordscale.txt').read_text().splitlines()
    p=[n for n in range(3,1550,2) if all(n%d for d in range(3,isqrt(n)+1,2))]
    assert p[99]>512 and prod(p[10:110])>=2**512
    count=0
    for j,old,base in [(226,629674,3350194294),(236,291138,1894665230),
                       (246,134657,1094013991),(256,62309,652790895)]:
        fixed,b,c=solve(p[:110],j)
        ii,=[i for i,t in enumerate(a) if t.startswith(f'J {j} ')]
        assert a[ii].split()[-2:]==list(map(str,[base,ceil(c*10**12)]))
        for b0,g in enumerate([4,5,6,8],1):
            cost=ceil((F(base,10**12)+fixed+b+g*c)*10**8)
            assert a[ii+b0].startswith(f'g {g} due {cost} x1e8 ')
            vals=[None]*4
            for branch,ix in [(0,[0,2]),(1,[1]),(2,[3])]:
                rows=(R/f'exactcap{branch}_check.txt').read_text().splitlines()
                u,=[s.split() for s in rows if s.startswith(f'best {j} 3072 ')]
                for i in ix:vals[i]=int(u[2*i+3])+old-cost
            assert vals==list(map(int,a[ii+b0].split()[-4:]))
            count+=len(vals)
    # Compare the clipped single-prime bound with 1 at the actual powers.
    tot=high=low=0
    for line in csv.reader((R/'sel.csv').open()):
        p,q,h,g=map(int,line)
        D=lcm(h,g);n=gcd(h,g);M=p//2;C=M//D
        d=D.bit_length()-1;f=n.bit_length()-1
        z=min(d,f+d//2-3)
        if z<18:continue
        J=prod(F(4,3) if r<=31 else F(2) for r in fk.factorize(D))
        J=min(J,max(F(4,3)**10,J/2))
        x=F(1,D*n)+max(F(208,100)/F(1,1)*up(F(1,(D*n)**2),3),F(4,p))
        y=F(1,2*C*D)+up(F(p),2)/(n*D)
        w=max(min(x,y),F(1,D))
        assert w*(1<<z)*(1<<((d-z+4)//5))<=1
        assert J>=1
        tot+=1;high+=int(z==d);low+=int(z<d)
    print('credits',count,'local bounds',tot,high,low,'PASS')
    # Certify all integer ceilings using separate fifth and square comparisons.
    ndata=0
    rows=Counter()
    for stem in ['0_32','32_256']:
        with (R/f'ordbins_{stem}.csv').open() as s:
            next(s)
            for line in csv.reader(s):
                j,d,f,m=map(int,line[:4])
                if 2**(3*(d+f))>=2**(5*j):continue
                z=min(2**d,2**(d//2+f)//8).bit_length()-1
                for J in range(23,j+1):rows[J,z]+=m
    for line in a[-16:]:
        j,z,len0,w,v,nt,mn=map(int,line.split())
        blocks={t:r for (u,t),r in rows.items() if u==j}
        assert len(blocks)==len0 and min(blocks)==mn and sum(blocks.values())==nt
        def sufficient(r,t,V):
            h=F(r*t*10**8,V)
            p=F(2**(2*t),2**j)
            return h**5<=2**(4*t) and (h<=p or (h-p)**2<=128**2*p)
        assert all(sufficient(r,t,v) for t,r in blocks.items())
        assert not sufficient(blocks[z],z,v-1)
        ndata+=len(blocks)
    print('boxed spans',ndata,'PASS')
if __name__=='__main__':verify()
