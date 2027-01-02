"""Here: python3 -I -B -S code/weightbands.py 4096 8 | cmp - code/receipts/weightbands4096_8.txt"""
from collections import defaultdict
from fractions import Fraction as F
from math import ceil,lcm,prod,isqrt,gcd
from pathlib import Path
from hashlib import sha256
from bisect import bisect_left
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diagcheck import root,fk,inflate,charge,exact,gamma16,cuts
from cost39 import S,J,factor
from rangesquare import read
bins=(1,3,5,7,11,13,17,31,97,241,397,599,743,997)
K=10**18

def parsefile(n,s,file):
    bands={}
    with file.open() as f:
        it=csv.reader(f)
        a,*head=next(it)
        N,t,n0,n1,h0,h1,peak=map(int,head)
        assert a=='bands' and (N,t)==(n,s)
        assert 0<=n1<=n0<=h0 and n1<=h1<=h0 and 0<=peak<=(1<<25)*7//8
        for k,i,m,*row in it:
            i,m=map(int,(i,m));r=tuple(map(int,row))
            key=(k,i,m);assert key not in bands
            assert 0<=i<42 and (k=='p' and m in bins or k=='n' and 0<=m<32)
            a,b,c,d,e,l,g,v,t,y=r
            assert min(r)>=0 and c>=a>=b and c>=d>=b and e>=l and a
            assert g>=v>=y and g>=t>=y and g-v>=t-y
            assert bool(e)==bool(g-v) and bool(l)==bool(t-y)
            if k=='n':
                assert a<<m<=c<a<<(m+1)
                assert (c<<m)-c<=e<(c<<(m+1))-c
            else:assert (m==1)==(i==0)
            bands[key]=r
    def check(k):
        a=[v for t,v in bands.items() if t[0]==k]
        return tuple(map(sum,zip(*a))) if a else (0,)*10
    a=check('p');assert check('n')==a and a[2:4]==(h0,h1)
    assert n0==sum(r[2] for (k,i,m),r in bands.items() if k=='p' and i==0)
    assert n1==sum(r[3] for (k,i,m),r in bands.items() if k=='p' and i==0)
    ex={}
    lines=file.with_suffix('.over').read_text().splitlines()
    k,*tail=lines.pop().split()
    nn,t,part,parts,rows,actual=map(int,tail)
    assert k=='end' and (nn,t)==(n,s) and 0<=part<parts<=16 and actual==n0
    more='' if parts==1 else f'_{part}_{parts}'
    assert file.stem==f'weightbands_{n}_{s}'+more
    for line in lines:
        q,i,*r=map(int,line.split())
        assert (q,i) not in ex and len(r)==22 and min(r)>=0
        assert cuts[s]<=q<cuts[s+1] and 0<=i<42 and (q//2)%parts==part
        assert r[2]>=r[0]>=r[1] and r[2]>=r[3]>=r[1]
        for o in [4,10,16]:
            lo,hi,v,w,x,y=r[o:o+6]
            assert lo<=hi<=(r[1] if o==16 else r[0]) and v<=w and x<=y and x<=v and y<=w
            assert bool(lo)==bool(x) and bool(hi)==bool(y)
        for k in (1,3,5):assert r[4+k]>=r[10+k]>=r[16+k]
        ex[q,i]=tuple(r)
    assert set(q for q,i in ex)<=set(fk.primes_upto(cuts[s+1]-1))
    def column(i):
        return [sum(v[m] for (q,k),v in ex.items() if k==i) for m in (0,1,2,3,7,19)]
    for i in range(42):
        assert column(i)==[sum(v[m] for (t,k,_),v in bands.items() if t=='p' and k==i) for m in (0,1,2,3,6,8)]
    return bands,ex,(part,parts,rows,n0,n1)
def parse(n,s,raw):
    mat,diag=read(n,s)[0]
    files=sorted(root.glob(f'weightbands_{n}_{s}*.csv'))
    assert files
    allrows=[parsefile(n,s,f) for f in files]
    part,t,c,n0,n1=zip(*(r[2] for r in allrows))
    assert sorted(part)==list(range(len(files))) and set(t)=={len(files)} and set(c)=={sum(n0)}
    assert sum(n0)==charge(raw,[s],range(5),n//512-2)['n']
    assert sum(n1)==charge(raw,[s],[0],n//512-2)['n']
    bands=defaultdict(lambda:[0]*10);ex={}
    for b,e,_ in allrows:
        for key,vals in b.items():
            for i,v in enumerate(vals):bands[key][i]+=v
        assert not ex.keys()&e.keys()
        ex.update(e)
    z=factor(s)
    assert z*sum(v[6] for key,v in bands.items() if key[0]=='p')==sum(map(sum,mat))
    assert z*sum(v[7] for key,v in bands.items() if key[0]=='p')==diag
    return {k:tuple(v) for k,v in bands.items()},ex

def oracle(n):
    """Independent data source and dictionary layout for the first two slices."""
    src=Path(f'.work/selplus_{n}_3_13.rows.csv')
    assert sha256(src.read_bytes()).hexdigest()==(root/f'selplus_{n}.txt').read_text().splitlines()[0].split()[-1]
    out=defaultdict(lambda:[0]*10);X=defaultdict(lambda:[0]*22)
    by=defaultdict(list);cap={}
    for line in (root/'cellgrid.txt').read_text().splitlines():
        l,i,y,x=map(int,line.split());cap[l,i]=y*S+x
    for p,q,h,g in csv.reader(src.open()):
        p,q,h,g=map(int,(p,q,h,g))
        if p>1<<41:by[q].append((p,h,g))
    def roll(q,u,c,w,x,a,b,h,y):
        f=fk.factorize(u)
        j=J*prod(3*t-4 if e==1 else 3*(t-1)*t**(e-1) for t,e in f.items())//(4**len(f))
        row=1,int(h>0),c,h,c*(c-1),h*(h-1),w*w*j,a*j,x*x*j,b*j
        l=u.bit_length()-1
        m=cap[q.bit_length()-1,l]
        z=F(4,3)**len(f)/(q*u)
        p0=int(z*m);p1=1+int(z*(m+1))
        ex=list(row[:4])
        for lo,hi in ((w-c,w),(max(0,y-c-1-(y>>39)),y),(x-h,x)):
            ex.extend((int(lo>p1),int(hi>p0),j*lo**2,j*hi**2,j*max(0,lo**2-p1**2),j*max(0,hi**2-p0**2)))
        r=X[q,l]
        for i,v in enumerate(ex):r[i]+=v
        for key in [('p',l,bins[bisect_left(bins,max(f,default=1))]),('n',l,c.bit_length()-1)]:
            z=out[key]
            for i,x in enumerate(row):z[i]+=x
    for q,pp in by.items():
        assert 3<q<=31
        table=defaultdict(lambda:[0]*7)
        for p,h,g in pp:
            d=lcm(h,g);r=d
            while not r%q:r//=q
            t=gamma16(d,h,g)
            a=S*inflate(r)/d;w=ceil(a*t/16);x=ceil(a) if p//2==d else 0
            w2=w*w;x2=x*x
            ds=[1]
            for m,e in fk.factorize(r).items():
                ds=[v*m**b for v in ds for b in range(e+1)]
            for u in ds:
                z=table[u];z[0]+=1;z[1]+=w;z[2]+=x;z[3]+=w2;z[4]+=x2;z[5]+=bool(x)
                if t==16:z[6]+=w
                else:
                    k=16*(d//u)//max(h//gcd(h,u),g//gcd(g,u))
                    m=min(t,k)*t<<70
                    z[6]+=ceil(a*(isqrt(m-1)+1)/(16<<35))
        for u,z in table.items():roll(q,u,*z)
    return {k:tuple(v) for k,v in out.items()},{k:tuple(v) for k,v in X.items()}

def gather(A,test):
    # total, diagonal, off-diagonal unit C=C'=1, same for unit diagonal
    a=[0]*4
    for s,z in enumerate(A):
        f=factor(s)
        for key,r in z.items():
            if test(*key):
                for i in range(4):a[i]+=r[6+i]*f
    g,d,u,h=a
    return g-d,d,u-h,h

def printer(A):
    def put(label,test):
        vals=gather(A,test)
        x=[i*K for i in vals]
        print(label,*[f'{int(y/(1+F(1,1<<22))**2)}:{ceil(y)}' for y in x])
    print('x1e18 lower:upper ordered off, diagonal, C=1 unit ordered off, C=1 unit diagonal')
    put('total',lambda t,i,m:t=='p')
    for s,z in enumerate(A):
        u,d,a,b=gather([z] if s<=1 else [{},{},z],lambda t,i,m:t=='p')
        print('top',cuts[s],cuts[s+1],*(ceil(y*K) for y in [u,d,a,b]))
    for q in bins:put('prime<='+str(q),lambda t,i,m:t=='p' and m<=q)
    for b in range(0,42,3):put('lg='+str(b)+'..'+str(b+2),lambda t,i,m:t=='p' and b<=i<b+3)
    for b in (0,1,2,3,4,6,8,10,12,14,16,18,20,22,24,28):
        put('occupancy<'+str(2**(b+1)),lambda t,i,m:t=='n' and m<=b)
    for b in (10,15,20,25,30,35,40):
        for q in (7,31,97,241):
            put(f'lg<{b},prime<={q}',lambda t,i,m:t=='p' and i<b and m<=q)
def main(n,k):
    assert n==4096 and 2<=k<=8
    raw,_=exact(n)
    A,B=zip(*(parse(n,s,raw) for s in range(k)))
    assert not A[0] and not B[0] and oracle(n)==(A[1],B[1])
    print('selector PASS',len(A[1]),len(B[1]))
    # D odd >1 and numerator a power of two: ceil=floor+1.
    ref=(root/f'sharedcredit{n}.txt').read_text().splitlines()[3:]
    for s,top in enumerate((31,97,241,397,599,743,997)[:k-1],1):
        for q in bins[:7]:
            H=prod(t for t in bins if t<=q)
            v=gather(A[:s+1],lambda t,i,m:t=='p' and m<=q)[2]
            lo,hi=[(x[2],x[3]) for line in ref if (x:=list(map(int,line.split())))[:2]==[top,H]][0]
            assert ceil(K*v)==hi and K*v>=lo and int(K*v/(1+F(1,1<<22))**2)<=lo
    print('cumulative checks PASS',7*(k-1))
    printer(A)
    print('x1e18 labels count units hits unithits, for each all / rho / C=1 unit: number over (lo hi) total (lo hi) excess (lo hi)')
    def exc(label,test):
        r=[0]*22
        for s,z in enumerate(B):
            f=factor(s)
            for (q,i),v in z.items():
                if test(q,i):
                    for k,x in enumerate(v):r[k]+=x*(1 if k<4 or (k-4)%6<2 else f)
        prices=[]
        for k,x in enumerate(r):
            prices.append(x if k<4 or (k-4)%6<2 else (int(x*K) if k%2==0 else ceil(x*K)))
        print('over',label,*prices)
    exc('full',lambda q,i:True)
    for s in range(k):exc('slice'+str(s),lambda q,i:cuts[s]<=q<cuts[s+1])
    for l in range(0,42,3):exc('lg'+str(l),lambda q,i:l<=i<l+3)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
