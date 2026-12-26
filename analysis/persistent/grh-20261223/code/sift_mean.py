"""Here: bash code/sift_mean.sh"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys,contextlib,io
sys.path.insert(0,str(Path(__file__).resolve().parent))
from center_tables import load,tables,tail,fk,sqrt_hi

cs=(1,3,5,7,9)
def check():
    head,rows=load('.work/sift_small.csv')
    assert head[:9]==[53,2,60,15,2**52,13,17,23,31]
    W=15015
    nt=0
    for ell in (13,11,7,5):
        H=W//ell
        for c in cs:
            for x in range(W):
                if gcd(x,ell)!=gcd(c,ell):continue
                old=gcd(c,15015//W)
                assert gcd(old*gcd(x,ell),15015//H)==gcd(c,15015//H)
                assert (x*59%W)%H==(x%H)*59%H
                nt+=1
        W=H
    assert W==3
    # Directly enumerate all odd smooth D below 2^20 and compare their
    # positive lower mass with the complete upper entries.
    ps=[i for i in fk.primes_upto(53) if i>2]
    U=2**52
    def gen(n,mass,k):
        if k<0:
            yield n,mass
            return
        yield from gen(n,mass,k-1)
        l=ps[k]
        a=mass*(F(4,3) if l<=31 else 2)
        while True:
            n*=l
            if n>=2**20:return
            yield from gen(n,a,k-1)
    tot=[[F() for c in cs] for l in range(20)]
    count=0
    for k,p in enumerate(ps):
        tab=[[0 for c in cs] for l in range(20)]
        for r,v in gen(1,F(1),k-1):
            d=r*p
            while d<2**20:
                m=(U*v)//d
                for i,c in enumerate(cs):
                    if gcd(2*c*d+1,15015)==1:tab[d.bit_length()-1][i]+=m
                count+=1;d*=p
        for l in range(19,-1,-1):
            for i in range(5):
                if l<19:tab[l][i]+=tab[l+1][i]
                tot[l][i]+=(4 if p<=31 else 3)*tab[l][i]**2
    assert all(tot[l][i]<=rows[l][i] for l in range(20) for i in range(5))
    print('compressions',nt,'enumerated D',count,'sifted lower tests PASS')
def read():
    h,rows=load('code/receipts/sift_final.csv')
    assert h[:9]==[30000000,16,60,1857858,2**52,2500,50000,1300000,7000000]
    rest=[tail(F(t,h[4])**2,h[0],4,F(2),0) for t in h[9:]]
    print('terminal factors',*[float(F(t,h[4])) for t in h[9:]])
    print('tails',*[float(r) for r in rest])
    return [[F(x,3*h[4]**2)+r for x,r in zip(row,rest)] for row in rows]

def cost(t,gs,j,curve):
    data=[]
    for i,(c,k) in enumerate(zip(cs,curve)):
        if k==0:continue
        n=j-(c-1).bit_length()
        b=F(1,2*c)+k*sqrt_hi(F(2*c+1,2**n))
        s=sqrt_hi(b*k);v=sqrt_hi(sqrt_hi((2*c+1)*k**3))
        data.append((i,n,b,s,v))
    m=sum(b*sqrt_hi(gs[n][i]) for i,n,b,x,y in data)**2
    v=F()
    for i,n,b,x,y in data:
        for r,h,z,u,w in data:
            a=t[(h+n)//2]
            v+=a[1]*x*u+a[2]*(x*w+y*u)+a[3]*y*w
    return m,v,sqrt_hi(m+v)
if __name__=='__main__':
    check()
    with contextlib.redirect_stdout(io.StringIO()):t=tables()
    g=read()
    for n in (33,34,35,36,37):print(n,*[float(b) for b in g[n]])
    assert g[37][0]<F('.001084230')
    for n,Y,K,cost_limit in ((37,1,32,2284),(37,3,32,3535),(37,5,16,3721),(37,9,10,4189),(37,9,16,4595),(37,9,32,5848),(48,9,128,2751),(60,9,1024,3413)):
        a,v,r=cost(t,g,n,[(K//c-(K//c%2==0)) if c<=Y else 0 for c in cs])
        assert r<F(cost_limit,100000)
        print(n,Y,K,*map(float,(a,v,r)))
