"""Here: python3 -I -B -S code/sharedtrue.py 4096 |cmp - code/receipts/sharedcredit4096.txt"""
import sys
from pathlib import Path
from collections import defaultdict
from hashlib import sha256
from fractions import Fraction as F
from math import lcm,gcd,ceil,prod
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diagcheck import charge,exact,root,cuts,inflate,fk

ps=(3,5,7,11,13,17)

def load(n):
    x={};z={}
    for line in (root/f'sharedtrue{n}.txt').read_text().splitlines():
        if line.startswith('q '):
            _,q,c,t,r,w=line.split()
            q=int(q);c,t,r,w=map(int,(c,t,r,w))
            assert q not in x and 0<=r<=t<=c and w>=r
            x[q]=(c,t,r,w)
            z[q]={}
        else:
            i,b,l,h=map(int,line.split())
            assert i not in z[q] and 0<=i<64 and b>0 and b%2==0 and 0<l<h
            assert i or b==x[q][1]*(x[q][1]-1)
            assert all(p<q for j,p in enumerate(ps) if i>>j&1)
            z[q][i]=b,l,h
    assert list(x)==list(fk.primes_upto(997)[1:])
    rows,_=exact(n)
    for i in range(8):
        c,t=map(sum,list(zip(*(x[q] for q in x if cuts[i]<=q<cuts[i+1])))[:2])
        assert c==charge(rows,[i],range(5),n//512-2)['n']
        assert t==charge(rows,[i],[0],n//512-2)['n']
    return x,z

def check(n,x,z):
    f=Path(f'.work/selplus_{n}_3_13.rows.csv')
    assert sha256(f.read_bytes()).hexdigest()==(root/f'selplus_{n}.txt').read_text().splitlines()[0].split()[-1]
    by=defaultdict(list)
    for line in f.read_text().splitlines():
        p,q,h,g=map(int,line.split(','))
        d=p>>1
        if p>1<<41 and lcm(h,g)==d:
            r=d
            while not r%q:r//=q
            by[q].append((r,int(F(inflate(r),d)*(1<<64))))
    l=0
    for q in fk.primes_upto(31)[1:]:
        assert len(by[q])==x[q][1]
        tot=defaultdict(lambda:[0]*3)
        rads=set()
        for r,a in by[q]:
            powers=[(1,0,4096)]
            Z=1
            for i,p in enumerate(ps):
                t=r;w=1;terms=powers.copy()
                while t%p==0:
                    t//=p;w*=p
                    h=(3*p-4) if w==p else 3*(p-1)*(w//p)
                    terms.extend((u*w,k|(1<<i),j//4*h) for u,k,j in powers)
                powers=terms;Z*=w
            rads.add(Z)
            for u,k,j in powers:
                r0=tot[u]
                if len(r0)==3:r0.extend([k,j])
                assert r0[3:]==[k,j]
                r0[0]+=1;r0[1]+=a;r0[2]+=a*a
        assert (len(rads),len(tot))==x[q][2:]
        v=defaultdict(lambda:[0,0,0])
        for c,s,t,k,j in tot.values():
            if c<2:continue
            a=v[k]
            a[0]+=c*(c-1);a[1]+=j*(s*s-t);a[2]+=j*((s+c)**2-t-2*s-c)
        assert dict((k,tuple(a)) for k,a in v.items())==z[q]
        if q>13:continue
        for m in (0,1,2,7,15,31,63):
            def w(d):
                y=1
                for i,p in enumerate(ps):
                    if m>>i&1:
                        while d%p==0:d//=p;y*=p
                return y
            lo=hi=0
            for r,a in by[q]:
                for t,b in by[q]:
                    if r==t and a==b:
                        # Different D may have the same low part. Check injectivity below.
                        continue
                    e=w(gcd(r,t))
                    j=4096*e/F(inflate(e))
                    assert int(j)==j
                    lo+=int(j)*a*b;hi+=int(j)*(a+1)*(b+1);l+=1
            assert len(set(by[q]))==len(by[q])
            assert lo==sum(v[1] for i,v in z[q].items() if i&m==i)
            assert hi==sum(v[2] for i,v in z[q].items() if i&m==i)
    print('selector q<=31 PASS',sum(map(len,by.values())),'ordered tests counting masks q<=13',l)

def show(x,z):
    print('counts, full, C=1, off-diagonal',sum(a[0] for a in x.values()),sum(a[1] for a in x.values()),sum(a[1]*(a[1]-1) for a in x.values()))
    print('cumulative top, support, lower, upper x1e18')
    for y in (31,97,241,397,599,743,997):
        for m in (0,1,2,3,7,15,31,63):
            u=prod(p for i,p in enumerate(ps) if m>>i&1)
            v=[sum((4 if q<=31 else 3)*a[k] for q in z if q<=y for i,a in z[q].items() if m&i==i) for k in (1,2)]
            lo=int(F(10**18*v[0],3<<140))
            hi=ceil(F(10**18*v[1],3<<140))
            print(y,u,lo,hi)
if __name__=='__main__':
    n=int(sys.argv[1]);assert n in (3072,4096)
    a,b=load(n)
    check(n,a,b);show(a,b)
