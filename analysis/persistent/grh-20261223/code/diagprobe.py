"""HEURISTIC. Here: python3 -I -B -S code/diagprobe.py 8 3072 | cmp - code/receipts/diagcompare8_3072.txt"""
from collections import Counter,defaultdict
from math import fsum,isclose,sqrt
from pathlib import Path
from statistics import stdev
from fractions import Fraction as F
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rangeprobe import ends,top,cuts,sizes,fk,meanse
from diagcheck import exact,charge,entry,root,S

def replay(kmax):
    assert kmax in (3,6,8)
    rows={};scales={};seen=set()
    def near(x,y):
        assert isclose(x,y,rel_tol=2e-14),(x,y)
    for a,b in [(0,3),(4,6),(7,8)]:
        if b>kmax:break
        with (root/f'diagprobe_{a}_{b}.txt').open() as f:
            for k in range(a,b+1):
                tag,r,n,p,z=next(f).split()
                n=int(n)
                assert tag=='scale' and int(r)==k and n==45000*sizes[0][k]
                scales[k]=float(p),float(z)
                if k==3:near(float(z),.9185186015152828)
                for i in range(32):
                    for c in range(4):
                        for l in range(2,8):
                            u,v,w,t,m,g,h,y,pk,p=next(f).split()
                            assert tuple(map(int,(u,v,w,t)))==(k,i,c,l)
                            m,g,p=map(int,(m,g,p))
                            h,y,pk=map(float,(h,y,pk))
                            assert (p!=0)==(m>0)==(pk>0)==(h>0)==(y>0)
                            assert 0<=g<=m<=n*22 and 0<=h<=y*(1+1e-14) and pk<=y*(1+1e-14)
                            if not g:near(y,h)
                            if p:
                                assert ends[l]<p<=ends[l+1]
                                if p<(1<<50):
                                    q,h1,g1,d,C,v1,G=entry(p)
                                    assert top[k]<q<=top[k+1] and jclass(C)==c
                                    assert d>300001 and (g or G==16)
                                    mu=1<<max(0,C.bit_length()-3)
                                    exp,Z=scales[k]
                                    chk=mu*(G/16)**2*Z*d**(-exp)/n
                                    assert isclose(chk,pk,rel_tol=2e-13)
                                    seen.add(p)
                            rows[k,i,c,l]=m,g,h,y,pk,p
            assert next(f,None)==None
    num=0
    lines=set()
    for path in sorted(root.glob('rangeprobe_3094132_45000_32_*.csv')):
        with path.open() as f:
            for row in csv.reader(f):
                if row[0]!='sum':continue
                k,o,i,n,b,l,m=map(int,row[1:8])
                if o or k>kmax or l<2 or l>7:continue
                y,p,r=map(float,row[8:])
                assert n==45000*sizes[0][k]
                c=cuts.index(b)
                assert (k,i,c,l) not in lines
                lines.add((k,i,c,l))
                L=[rows[k,i,a,z] for a in range(c+1) for z in range(2,l+1)]
                assert sum(x[0] for x in L)==m
                near(fsum(x[3] for x in L),y)
                near(max(x[4] for x in L),p)
                assert p*p<=r*(1+1e-14) and r<=y*p*(1+1e-14)
                num+=1
    assert num==len(rows)==(kmax+1)*32*24
    print('checks',num,'extrema',len(seen))
    return rows
def jclass(C):
    return sum(C>v for v in cuts)
def analyze(kmax,endmax):
    assert endmax in (3072,4096)
    r=replay(kmax)
    def show(a,b,c,d,n,table=None):
        L=[[r[k,i,t,j] for k in range(a,b+1) for j in range(2,n+1) for t in range(c,d+1)]for i in range(32)]
        H=sum(z[0] for row in L for z in row)
        G=sum(z[1] for row in L for z in row)
        unit,us=meanse([fsum(z[2] for z in row)for row in L])
        total,ts=meanse([fsum(z[3] for z in row)for row in L])
        extra,es=meanse([fsum(z[3]-z[2] for z in row)for row in L])
        out=[unit,us,total,ts,extra,es]
        if table:
            true=[0,0]
            for k,s in enumerate([(0,),(1,),(2,),(3,4,5,6,7)]):
                if a<=k<=b:
                    f=(F(4,3) if k<=1 else F(1))/S
                    t=charge(table,s,range(c,d+1),2*n)
                    true[0]+=t['unit']*f
                    true[1]+=t['up']*f
            out += [*true,true[1]-true[0]]
        print('set',a,b,c,d,n,H,G,*(format(float(x),'.12g') for x in out))
    print('bands a..b strata c..d end hits G>1 unit se total se extra se [direct unit, total and difference]')
    for n,end in [(2,3072),(3,4096)]:
        if end>endmax:continue
        E,_=exact(end)
        for a in (1,2,3):
            show(a,a,0,3,n,E)
            if a==3:
                for c in range(4):show(a,a,c,c,n,E)
        show(0,3,0,3,n,E)
    for k in range(1,kmax+1):show(k,k,0,3,7)
    show(0,kmax,0,3,7)
if __name__=='__main__':analyze(*map(int,sys.argv[1:]))
