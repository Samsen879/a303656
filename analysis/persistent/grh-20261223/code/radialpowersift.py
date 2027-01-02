"""Here after bash code/radialshift.sh and bash code/radialpowersift.sh 1, 2 and 3:
python3 -I -B -S code/radialpowersift.py check | cmp - code/receipts/radialpowersift_check.txt
python3 -I -B -S code/radialpowersift.py price | cmp - code/receipts/radialpowersift_price.txt"""
import sys
from collections import defaultdict,Counter
from fractions import Fraction as F
from math import prod,ceil,comb
from functools import cache
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radial import bg
from radialfilter import invI,fk,fac,ds,cap,price,direct,read as filtered
from radialpowercost import V,base,total
def read(s,test=False):
    return filtered(s,test,True)
def pair(p,h):
    a,b=bg(p,h)
    return a,b*(1-F(1,p**(h-1)*(p+1)))
@cache
def local(e):
    v=[F(1)]+[F()]*cap
    for l,a in fac(e).items():
        x,y=pair(l,a)
        t=[w*x for w in v]
        for j,w in enumerate(v):t[min(j+1,cap)]+=w*y
        v=t
    if e<16384:assert sum(v)==price(e)
    return v
def subsets():
    n=0
    for e in range(1,5000,2):
        v=local(e)
        t=Counter();powers=fac(e)
        for d in ds(prod(powers)):
            a=F(1)
            for l,h in powers.items():
                b=bg(l,h)[0]
                a*=price(l**h)-b if d%l==0 else b
            t[len(fac(d))]+=a;n+=1
        assert all(t[j]==y for j,y in enumerate(v))
    print('subsets',n)
    n=0
    for P in ([37],[139,149,151,157],[251,257,263,269],[277,281,283,293,307,311]):
        L=min(P);rho=F(1,L);s=sum(F(2,l)for l in P)
        H=15;L*=L+1
        actual={(0,0):F(1)}
        for p in P:
            out=defaultdict(F,actual)
            for (k,j),x in actual.items():
                for a in range(1,H+1-k):
                    u,v=pair(p,a)
                    w=x/(invI(p)**2*p**(2*a))
                    out[k+a,j]+=w*u
                    out[k+a,j+1]+=w*v
            actual=out
        Y=defaultdict(F)
        for m in range(1,H+1):
            t=defaultdict(F)
            for b in range(1,m+1):
                z=s**b/2**(b-1)*comb(m-1,b-1)*rho**(m-b)
                for j in range(b+1):t[j]+=z*comb(b,j)/L**(b-j)
            for j in range(cap+1):
                w=(s/L if j==0 else s if j==1 else 0) if m==1 else 0
                Y[m,j]=w+(rho+s/(2*L))*Y[m-1,j]+s*Y[m-1,j-1]/2
                assert Y[m,j]==t[j]>=actual.get((m,j),0)
                n+=1
    print('grouped powers',n)
def orbit(R,p,b,N,rec):
    I=1/invI(p)
    ell=(11,13,17) if R==105 else (17,19,23,29,31)
    G=F(p-1,p-2)**2 if p in ell else F(1)
    def advance(a):
        i,j=divmod(a,R);return min(i+b,N)*R+j*p%R
    H=defaultdict(F);T=defaultdict(F);Z=defaultdict(F);Y=defaultdict(F)
    n=used=0
    for a,(x,*_)in rec.items():
        if not x:continue
        used+=1
        Z[a]+=x
        path=[];seen={}
        k=advance(a)
        # Ensure the first power is never in the artificial period.
        path.append(k);k=advance(k)
        while k not in seen:
            seen[k]=len(path);path.append(k);k=advance(k)
        r=seen[k];period=len(path)-r
        for i,t in enumerate(path,1):
            h=F(x,p**i);g=h/p**i
            A,B=pair(p,i)
            # Sum repeated powers using the exact return time of this orbit.
            if i>r:
                u=F(1,1-F(1,p**period));v=F(1,1-F(1,p**(2*period)))
                assert i>=2
                B=(A+B)*u-A*v
                A*=v
                H[t]+=h*u;T[t]+=g*v
            else:
                T[t]+=g;H[t]+=h
            Z[t]+=I**2*G*g*A
            Y[t]+=I**2*G*g*B
            n+=1
    assert used==70
    assert set(H)|set(T)|set(Z)|set(Y)<=set(rec)
    for k,(x,u,v,h,t,l) in rec.items():
        assert H[k]<=h and l<=T[k]<=t and Z[k]<=u and Y[k]<=v,(p,k)
    return n,len(rec)
def shifts():
    sizes=Counter()
    for row in (Path('.work')/'radialshift.txt').read_text().splitlines()+['group']:
        if row.startswith('group'):
            if sizes['groups']:
                n,m=orbit(R,p,b,N,rec);sizes['walk']+=n;sizes['cells']+=m
            if row=='group':break
            sizes['groups']+=1
            R,p,b,N=map(int,row.split()[1:]);rec={}
        else:
            k,*g=map(int,row.split());assert k not in rec and len(g)==6;rec[k]=g
    assert sizes['groups']==26
    print('shift groups, orbit terms, reported cells',*sizes.values())
def show():
    saved={int(a[1]):int(a[6])for a in map(str.split,Path('code/receipts/radialmean_price.txt').read_text().splitlines()) if a[0]=='row'}
    assert set(saved)==set(range(4))
    for s in [1,2,3]:
        d=read(s)
        for z,g in ((28,6),(32,7),(40,8),(64,10)):
            v=[sum(a[1:g+1])for a in d]
            print('degrees',s,z,*(ceil(x*10**18)for x in v))
            print('sum',s,z,ceil(sum(v)*10**18))
            if z==64:continue
            a,t,h,j=base(s,z)
            b=(a-saved[s],t,h,j)
            for K in range(8,17):
                e=ceil(sum(v[K:])*10**18)
                for k in [12,16,20]:
                    D=e+ceil(F(V[s],2**k))
                    print('keep',s,z,K,k,e,D,total(b,D))
if __name__=='__main__':
    if sys.argv[1:]==['check']:
        shifts();subsets();direct(read,local)
    else:
        assert sys.argv[1:]==['price'];show()
    print('PASS')
