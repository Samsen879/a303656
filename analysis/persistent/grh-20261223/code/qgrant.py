"""Here: bash code/qcheck.sh && bash code/qgrant.sh 4 6 3001 3200 && python3 -I -B -S code/qgrant.py"""
from pathlib import Path
from math import prod,gcd,isqrt
import sys
from array import array
BASE=3486784401
W=255
assert BASE==3**20
def prime(x):
    return x>=2 and all(x%k for k in range(2,isqrt(x)+1))
alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
inv={c:i for i,c in enumerate(alphabet)}
def unpack(row):
    assert len(row)==4*((W+1)//2)
    for i in range(0,len(row),4):
        a,b,c,d=map(inv.__getitem__,row[i:i+4])
        v=(b<<12)|(c<<6)|d
        assert not a or v>=1<<17
        yield v<<a
def read(path,stats=False):
    a,b,u,v=map(int,Path(path).stem.split('_')[1:])
    assert 4<=a<b<=8192 and a%2==b%2==0 and W<u<v<=2000001
    n=sum(map(prime,range(u,v)))
    assert 1<=n<=(1024 if u>=1000001 else 512 if u>=500001 else 64)
    with open(path) as f:
        key,*r=next(f).split()
        assert key=='grant' and list(map(int,r))==[a,b,u,v,W,n]
        key,*r=next(f).split()
        yy,tt,ss,ff,cc,mm,xx,checksum=map(int,r)
        assert key=='stats' and yy>0 and tt>=ss>=ff>=cc+mm>=xx>=0 and 0<=checksum<1<<64
        out=[]
        low=slots=kept=cnt=hits=0
        for j in range(a,b,2):
            l,t,k,h,row=next(f).split()
            assert int(l)==j
            t,k,h=map(int,(t,k,h))
            assert 0<=k<=t and k<=h
            cnt+=t;kept+=k;hits+=h
            vs=list(unpack(row))
            low+=sum(vs)
            slots+=sum((1<<max(0,x.bit_length()-18))-1 for x in vs)
            out.append((t,k,h,vs))
        key,*r=next(f).split()
        t,k,h,y=map(int,r)
        assert key=='end' and not f.read() and t==cnt==xx and k==kept and h==hits
        assert low<=y<=low+slots
        if stats:print('load',a,b,u,v,n,cnt,kept,hits,low,y)
    return out

def pilot():
    path='.work/qgrant_4_6_3001_3200.txt'
    (t,k,h,V),=read(path,True)
    # F(n)=2^20 n/I(n) on odd n. Invert by subtracting J(d)
    # from every proper multiple of d, in order of increasing d.
    L=(6<<30)//3001+1
    F=array('Q',(i<<20 for i in range(L)))
    for p in range(3,L,2):
        if F[p]!=p<<20:continue
        for y in range(p,L,2*p):
            F[y]=F[y]*3//4 if p<=31 else F[y]//2
    J=F[:]
    for d in range(1,L,2):
        for m in range(3*d,L,2*d):J[m]-=J[d]
    assert min(J[1::2])>0
    hh=kk=tt=0
    sums=[0]*(W//2+1)
    for l in open('.work/qbench_4_6_3001_3200.txt'):
        if l.startswith('stats'):break
        p,q,c,D=map(int,l.split())
        assert 3001<=q<3200 and D%q==0
        tt+=1
        r=D//q
        if c>W or r%q==0:continue
        kk+=1
        num=(r<<20)**2*BASE;den=F[r]**2<<20
        y=(1<<116)//D**2
        for d in range(1,W//c+1,2):
            if r%d:continue
            hh+=1
            w=c*d
            x,rem=divmod(num*J[r//d],den)
            assert rem==0
            sums[w//2]+=x*y>>24
    assert (tt,kk,hh)==(t,k,h)
    full=[v//BASE>>20 for v in sums]
    assert sum(full)==int(Path(path).read_text().split()[-1])
    assert [v>>(s:=max(0,v.bit_length()-18))<<s for v in full]==V
    print('direct Mobius',L,tt,kk,hh,len(V),sum(V),sum(full),'PASS')
if __name__=='__main__':pilot()
