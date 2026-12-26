#!/usr/bin/env python3
"""Here: python3 -I -B -S code/model.py .work/sim-{0,4,8}.csv"""
from collections import defaultdict
from fractions import Fraction as F
from math import sqrt,prod,gcd,lcm
from statistics import mean,stdev
from pathlib import Path
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
import windows as w

def local():
    # Probability masses for independent uniform elements of a cyclic group.
    for l in (3,5,7,11):
        for e in (1,2,3):
            n=l**e
            from collections import Counter
            m=Counter(gcd(u,n) for u in range(n))
            assert F(sum(x*y for a,x in m.items() for b,y in m.items() if gcd(a,b)==1),n*n)==1-F(1,l*l)
            for a,x in m.items():
                if a==1:continue
                v=F(x*m[1],n*n-n*n//l**2)
                assert v==F(1,l+1)*F(l-1 if a<n else l,a)
            assert F(m[1]**2,n*n-n*n//l**2)==F(l-1,l+1)
    # Directly check min-ratio formula against (9), including unequal top depths.
    z=0
    for q in (3,5,7,37):
        vals=[l for l in (3,5,7,11,31) if l<q]
        shapes=[]
        for r in (1,*vals,prod(vals),prod(vals)**2):
            for a in (q,q*q):
                D=r*a
                for i in (1,q,*(t for t in vals if r%t==0)):
                    for j in (1,q,*(t for t in vals if r%t==0)):
                        if gcd(i,j)==1:shapes.append((D,i,j,r,a))
        for x,i,j,r,L in shapes:
            for y,i1,j1,u,L1 in shapes:
                m=x//i;n=x//j;xx=y//i1;yy=y//j1
                v1=w.periods(m,n,q);v2=w.periods(xx,yy,q)
                R=gcd(r,u);A=R//gcd(v1[0],v2[0]);B=R//gcd(v1[1],v2[1])
                t=min(i,j);s=min(i1,j1)
                fac=min(F(s*i,A),F(t*i1,A),F(s*j,B),F(t*j1,B))
                full=w.exact((1,q,x,x),(2,q,y,y))
                val=w.exact((1,q,m,n),(2,q,xx,yy))
                assert full*fac==val and fac<=s*t
                z+=1
    print('local cyclic laws checked, exact pair ratios',z)

def load(paths):
    runs={}
    data=defaultdict(dict)
    for p in paths:
        with open(p) as f:
            for row in csv.reader(f):
                b,k,t=map(int,row[1:4])
                if row[0]=='run':
                    assert (b,k,t) not in runs and int(row[5])==20261226+b*1000+2*k+t
                    runs[b,k,t]=int(row[4])
                else:
                    z,j,c,s,h=map(int,row[4:9])
                    assert row[0]=='row' and 0<=j<19 and 0<=z<7 and c in (0,1) and s in (0,1)
                    key=k,t,j,c,s
                    assert (b,k,t) in runs and key not in data[b,z]
                    u,v,m=map(float,row[9:])
                    assert 0<m<=u*1.000001 and 0<h<=runs[b,k,t] and u*u<=v*h*1.000001
                    data[b,z][key]=u,v,m
    assert set(runs)=={(b,k,t) for b in range(12) for k in range(9) for t in (0,1)}
    assert all(len({runs[b,k,t] for b in range(12)})==1 for k in range(9) for t in (0,1))
    print('batches',12,'draws',sum(runs.values()),'per batch',sum(runs.values())//12)
    return data

def main(paths):
    local()
    raw=load(paths)
    def stat(z,fn):
        batches=[];second=0;peak=0
        for b in range(12):
            y=0
            for key,(u,v,m) in raw[b,z].items():
                if fn(*key):
                    y+=u;second+=v;peak=max(m,peak)
            batches.append(y)
        return mean(batches),stdev(batches)/sqrt(12),sqrt(second)/12,peak/12
    def fmt(a):return ' '.join('%.10f'%x for x in a)
    def head(k,t,j,c,f):return j<9
    def rest(k,t,j,c,f):return j>=9
    print('model prefix(mean,se) tail(mean,se,raw-rms/sqrtN,largest) normalized tail by observed prefix')
    target=.005181480011
    for z in range(7):
        a=stat(z,head);b=stat(z,rest)
        print(z,fmt(a[:2]),fmt(b),fmt([b[0]*target/a[0]]))
    z=4
    print('M4 split by term (mean,se,raw-rms/sqrtN,largest)')
    for name,fn in [
        ('diag',lambda k,t,j,c,f:j>=9 and t==0),
        ('off',lambda k,t,j,c,f:j>=9 and t==1),
        ('cross',lambda k,t,j,c,f:j>=9 and c==1),
        ('inside',lambda k,t,j,c,f:j>=9 and c==0),
        ('at-least-one A>X^.115',lambda k,t,j,c,f:j>=9 and f==1),
        ('neither',lambda k,t,j,c,f:j>=9 and f==0)]:
        print(name,fmt(stat(z,fn)))
    _,_,tab,diag=w.read('code/receipts/dyad.csv')
    extra=F(112728800739406906048013,10**30)
    print('M4 bands. observed prefix (k>=5 pooled at k=5), simulated prefix, tail(mean,se,raw,peak), cross')
    adj=0
    for k0 in range(9):
        obs=float(w.total(tab,lambda key:key[0]==k0)[1]+extra*(k0==3))
        a=stat(z,lambda k,t,j,c,f:k==k0 and j<9)
        b=stat(z,lambda k,t,j,c,f:k==k0 and j>=9)
        u=stat(z,lambda k,t,j,c,f:k==k0 and j>=9 and c==1)
        print(k0,fmt([obs,*a[:2],*b,u[0]]))
    for k0 in range(6):
        obs=float(w.total(tab,lambda key:key[0]==k0)[1]+extra*(k0==3))
        a=stat(z,lambda k,t,j,c,f:min(k,5)==k0 and j<9)
        b=stat(z,lambda k,t,j,c,f:min(k,5)==k0 and j>=9)
        adj+=obs*b[0]/a[0] if k0 and a[0] else b[0]
    print('M4 band-calibrated excluding q=3 rescaling',fmt([adj]))
    print('max p window, observed prefix, M4 all, diagonal, double cross, comparison M1/M2/M3/M5/M6')
    for j0 in range(19):
        obs=float(w.total(tab,lambda key:key[2]==j0)[1]+extra*(j0==8))
        a=stat(z,lambda k,t,j,c,f:j==j0)
        d=stat(z,lambda k,t,j,c,f:j==j0 and not t)
        u=stat(z,lambda k,t,j,c,f:j==j0 and c==1)
        cmp=[stat(i,lambda k,t,j,c,f:j==j0)[0] for i in (1,2,3,5,6)]
        print(j0,fmt([obs,*a[:2],d[0],u[0],*cmp]))
    print('upper-q decade ratios and extrapolated last/4, last, 2*last (scenario choices)')
    a=[stat(z,lambda k,t,j,c,f:k==kk and j>=9)[0] for kk in range(5,9)]
    print(fmt([a[i]/a[i-1] for i in range(1,4)]+[a[-1]/4,a[-1],2*a[-1]]))
    print('M4 scenario: multiply tail by 1 to 4 incl last/4 correction')
    x=stat(z,rest)[0]+a[-1]/4
    print(fmt([r*x for r in (1,1.5,2,3,4)]),'budget factor',fmt([.038818519988250877/x]))
    # ratios for common calibrated windows
    print('M4 holdout train j<=27, test j=28..31, test estimate, observed test, out-of-sample ratio')
    train=float(w.total(tab,lambda key:key[2]<=4)[1])
    train_sim=stat(z,lambda k,t,j,c,f:j<=4)[0]
    test_sim=stat(z,lambda k,t,j,c,f:5<=j<=8)[0]
    hold=train*test_sim/train_sim
    print(fmt([train,train_sim,hold,target-train,hold/(target-train)]))
if __name__=='__main__':
    assert __debug__
    main(sys.argv[1:])
