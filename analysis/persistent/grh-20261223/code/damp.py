"""Here: python3 -I -B -S code/damp.py test; python3 -I -B -S code/damp.py report"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
from functools import lru_cache
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mainterm import Q,prices,norms
from complement import ehi,fk,loglo
from compare import large,small,sqhi
G=1<<40
B=1<<84
H=1<<100
root=Path('code/receipts')
def up(n,d):return (n+d-1)//d
def grid(f):
    d={}
    for r in csv.DictReader(open(f)):
        k,i,j,v=map(int,r.values())
        assert 18<=k<=120 and 0<=j<=i<=8 and (k,i,j) not in d and 0<v<2**60
        d[k,i,j]=v
    assert len(d)==103*45
    return d
def high(f,last=26):
    d={};count={}
    for row in csv.DictReader(open(f)):
        k,n,i,j,a=map(int,row.values())
        assert 18<=k<=last and (n>0)==(k<last)
        assert 0<=j<=i<=8 and (k,i,j) not in d and 0<=a<2**100
        d[k,i,j]=a
        assert count.setdefault(k,n)==n
    assert len(d)==(last-17)*45
    return d,count
def smallcheck():
    # 25 primes on the whole 91 x 91 grid, including asymmetric shifts.
    u=2;n=91
    w=[min(G,up(G*38*u,u+i)) for i in range(n)]
    a=[[up(x*y,G) for y in w] for x in w]
    for p in fk.primes_upto(101)[1:]:
        b=(p**u).bit_length()-1
        def op(a,dx,dy):
            out=[[0]*n for _ in range(n)]
            for i in reversed(range(n)):
                for j in reversed(range(n)):
                    k,l=min(n-1,i+b*dx),min(n-1,j+b*dy)
                    out[i][j]=up(a[i][j],p-1) if (i,j)==(k,l) else up(a[k][l]+out[k][l],p)
            return out
        def s(x):return x+up(x,p-1)+up(x,(p-1)*(p*p-p-1))
        x=op(a,1,0);y=op(a,0,1)
        z=op([[t+h+v for t,h,v in zip(*lines)] for lines in zip(a,x,y)],1,1)
        for i in range(n):
            for j in range(n):
                v=s(x[i][j]+y[i][j]+s(z[i][j]))
                a[i][j]+=up(4*v,3) if p<=31 else 2*v
    for (k,i,j),v in grid('.work/damp_101_2_45.csv').items():
        assert v==a[min(n-1,u*(k+18*i))][min(n-1,u*(k+18*j))]
    print('small grid PASS')
def bandcheck():
    c,n=high('.work/dampband_19.csv',19)
    v=dict.fromkeys(((i,j)for i in range(9) for j in range(9)),0)
    t=v.copy();v[0,0]=B
    primes=[p for p in fk.primes_upto(Q*2)if p>Q]
    assert n[18]==len(primes)==20390
    def bump(i):return min(i+1,8)
    src={(i,j):[(x,y) for x,y in v for w in ((bump(x),y),(x,bump(y)),(bump(x),bump(y))) if w==(i,j)] for i,j in v}
    for p in primes:
        for z,m in v.items():t[z]+=up(m*10001,p**2*10000)
        v={z:m+up(2001*sum(v[w]for w in src[z]),1000*p) for z,m in v.items()}
    for (k,i,j),a in c.items():assert a==(t if k==18 else v)[i,j]
    print('block 18 upper and lower triangles PASS')
def largecheck():
    s=F(100001,100000);x=F(1,Q)
    assert 1+1/(Q-1-x)<=s
    assert 2*s/(1-x)<=F('2.001') and 2*s*s*(1+x)/(1-x)**2<=F('2.001')
    assert (s/(1-x))**2<F('1.0001')
    assert 1+F(1,Q)<s
def damped(folder=root):
    largecheck()
    g=grid(folder/'damp_262144_5_200.csv')
    w,count=high(folder/'dampband_26.csv')
    assert sum(count.values())==3957809-23000 # pi(2^26)-pi(2^18)
    def tile(k,m):
        return F(sum(g[k,i,j]*w[m,i,j]*(1+(i!=j)) for i in range(9) for j in range(i+1)),G*B)
    pp=H;k=18;out=[]
    for h in large:
        z=F()
        while k<min(120,h):
            if k<26:z+=tile(k,k)
            else:
                pp=ceil(pp*ehi(F(7,k)))
                z+=F(pp,H*k*2**k)*tile(k,26)
            k+=1
        if h>120:z+=F(3*pp,H*120*2**120)*tile(120,26)
        out.append(z)
    return out
@lru_cache(None)
def values():
    a,b=prices('code/receipts/calibrated.csv',True)
    y=damped()
    assert len(y)==len(large)
    return a[:len(small)]+[min(t,r) for t,r in zip(a[len(small):],y)],b
def update():
    a,b=values()
    v=norms((a,b),F('1.846'))
    print('end base square up x1e15, combined norm up x1e12')
    for h,y,u in zip(large,a[len(small):],v[len(small):]):
        print(h,ceil(y*10**15),ceil(u*10**12))
    print('large / total norms up x1e12',
           *(ceil(sqhi(sum(t*t for t in group))*10**12) for group in (v[len(small):],v)))
if __name__=='__main__':
    if sys.argv[1]=='test':smallcheck();largecheck();bandcheck()
    elif sys.argv[1]=='report':update()
    else:raise ValueError
