"""Here: python3 -I -B -S code/rangesquare.py 3072 8 | cmp - code/receipts/squares3072_8.txt"""
import csv,sys
from math import ceil,fsum,sqrt
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
from statistics import stdev
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import factor
from fold import load,root
from rangeprobe import Q,top

def psd(z):
    # Symmetric elimination over the rationals; zero pivot forces a zero row.
    v=[list(map(F,row)) for row in z]
    while v:
        h=v[0][0]
        assert h>=0
        if h:
            v=[[x-y*row[0]/h for x,y in zip(row[1:],v[0][1:])] for row in v[1:]]
        else:
            assert not any(v[0]);v=[row[1:] for row in v[1:]]
def read(n,s):
    m=n//512-2
    matrix=[[[0]*m for _ in range(m)] for _ in range(2)]
    diag=[0]*2
    sums=[Counter() for _ in range(m)]
    seen=[];parts=0;labels=0;full=0;peak=0;store=0;maxc=0;hiVisits=0
    for f in sorted(root.glob(f'rangesquare_{n}_{s}_*.csv')):
        with f.open() as stream:
            rows=csv.reader(stream)
            def get(tag):
                name,*r=next(rows)
                assert name==tag
                v=list(map(int,r));assert min(v)>=0
                return v
            w,t,a,b=get('square')
            assert (w,t)==(n,s) and (not parts or parts==b) and 0<=a<b<=64
            assert f.name==f'rangesquare_{n}_{s}_{a}_{b}.csv'
            parts=b
            x,=get('full')
            assert not seen or full==x
            full=x;seen.append(a)
            groups,mx,k,hv=get('summary')
            assert groups<=top[4] and k<=hv and mx<=(1<<25)*7//8
            peak=max(peak,mx);store=max(store,k);hiVisits+=hv
            for i in range(m):
                l,nt,vis,sp,high,c,d,e=get('group')
                assert i==l and nt<=vis<=8192*nt and max(sp,high)<=nt and e<=d
                assert bool(d)==bool(nt)==bool(c) and bool(high)==bool(e)==(c>4095)
                for z,v in enumerate([d,d-e]):diag[z]+=v
                maxc=max(c,maxc);labels+=nt
                sums[i].update(new=nt,visits=vis,special=sp,high=high)
                for j in range(i+1):
                    l,r,u,v=get('cell')
                    assert (l,r)==(i,j) and 0<=v<=u
                    if i==j:assert u>=d and v>=e and u-v>=d-e
                    matrix[0][i][j]+=u
                    matrix[1][i][j]+=u-v
            assert next(rows,None) is None
    assert parts and sorted(seen)==list(range(parts)) and full==labels
    high=sum(x['high'] for x in sums)
    assert high<=hiVisits<=8192*high
    for z in matrix:
        for i in range(m):
            for j in range(i):z[j][i]=z[i][j]
        psd(z)
    scale=factor(s)
    for i in range(m):
        a=1024+512*i;b=a+512
        if s<2:
            def tiny(r):return load(root/f'tiny0_{r}_0_2.csv')[1][s]
            d1=tiny(b);d0=tiny(a)
            for q in ('new','visits','special'):assert sums[i][q]==d1[q]-d0[q]
            assert sum(sum(r[:i+1])for r in matrix[0][:i+1])<=d1['Gi']-tiny(1024)['Gi']
        else:
            tag,g,_,c,_,_=load(root/f'low{a}_{b}_{s}_{s+1}.csv')
            assert tag==('low',a,b,s,s+1)
            for q in ('new','visits','special'):assert sums[i][q]==g[s][q]
            assert matrix[0][i][i]==g[s]['Gi']
    print('slice',s,labels,high,maxc,sum(x['visits'] for x in sums),peak,store,hiVisits)
    return [([[scale*a for a in r] for r in z],scale*d) for z,d in zip(matrix,diag)]
def sumv(E,m):
    z=[[0]*m for _ in range(m)]
    diag=0
    for g,d in E:
        diag+=d
        for i in range(m):
            for j in range(m):z[i][j]+=g[i][j]
    return (sum(map(sum,z)),sum(z[i][i] for i in range(m)),diag,z)
def probe(n,k):
    assert n in (3072,4096) and k in (4,8)
    i=2 if n==3072 else 3
    assert Q[i]==(2,n//1024-1)
    data={}
    for f in sorted(root.glob('rangeprobe_3094132_45000_32_*.csv')):
        with f.open() as inp:
            for row in csv.reader(inp):
                if row[0]=='sum' and row[5]=='4095' and int(row[6])==i:
                    s,o,b=map(int,row[1:4])
                    if s>3:continue
                    key=(s,o,b)
                    assert key not in data
                    data[key]=float(row[8])
    # square slice 0 and band 0 are both q=3. Band 3 combines slices 3..7.
    def values(band,orders=(0,1)):
        return [fsum(data[s,o,i] for s in band for o in orders)for i in range(32)]
    def calc(t):
        a=fsum(t)/len(t)
        return a,stdev(t)/sqrt(len(t))
    return [calc(values(r))for r in ([1],[2],[3],[0,1,2,3])]+[calc(values([0,1,2,3],[0]))]
def main(n,k):
    assert n in (3072,4096) and k in (4,8)
    E=[read(n,s) for s in range(k)]
    m=n//512-2
    def bounds(t):
        mul=10**15
        return int(t*mul/(1+F(1,1<<22))**2),ceil(t*mul)
    print('bounds x1e15: all sum, same chunks, actual diagonal, cross chunks, all ordered pairs with C>4095 at one or both ends')
    for i in range(1,m+1):
        x,y,d,z=sumv([g[0] for g in E],m)
        v,w,h,q=sumv([g[1] for g in E],m)
        A=sum(sum(r[:i])for r in z[:i]);B=sum(sum(r[:i])for r in q[:i])
        print('prefix',1024+512*i,*bounds(A),*bounds(B))
    print('full',*bounds(x),*bounds(y),*bounds(d),*bounds(x-y),*bounds(x-v))
    print('cut',*bounds(v),*bounds(w),*bounds(h),*bounds(v-w))
    for i,r in enumerate(z):
        print('split',i,*(ceil(t*10**15) for t in r))
    if k==8:
        assert sum(map(sum,E[0][0][0]))==0
        vals=probe(n,k)
        print('comparison q=5..31 37..97 101..997 all diag. matched C<=4095; mean SE and z relative to exact upper')
        for a,(avg,se) in zip([(1,2),(2,3),(3,8),(0,8),None],vals):
            exact=sumv([g[1] for g in E[slice(*a)]],m)[0] if a else h
            print('band',a,*bounds(exact),'%.11g %.11g %.4f'%(avg,se,(avg-float(exact))/se))
if __name__=='__main__':main(*map(int,sys.argv[1:]))
