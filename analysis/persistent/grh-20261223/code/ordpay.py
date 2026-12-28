"""Here: python3 -I -B -S code/ordpay.py 8 (or 32)"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt,ceil
from functools import lru_cache
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordgroups import levels,ranges,S
from ufront import ledger
from frontbands import a,b,A,prefix,cuts,up,dual,sq
root=Path('code/receipts')
grid=1<<176
def sr(x):
    y=isqrt(x.numerator*grid*grid//x.denominator)
    return F(y+int(y*y<x*grid*grid),grid)
def data(u,mode=0,full=False):
    label=f'couple{mode}' if mode else 'ordcap'
    hd,k,t,*lines=csv.reader(open(root/f'{label}_{u}.csv'))
    assert hd[:3]==[label,'0',str(u)] and list(map(int,hd[4:]))==[len(ranges)-1,1077870,S]
    assert k==['J',*map(str,levels)] and t==['cuts',*map(str,ranges)]
    assert len(lines)+1==len(ranges) and ranges[:len(cuts)]==cuts and cuts[-1]==1<<40
    out=[]
    for j,r in enumerate(lines):
        assert r[:2]==['fee',str(j)] and len(r)==len(k)+1
        col=list(map(int,r[2:]))
        assert all(x>=y>=0 for x,y in zip(col,col[1:]))
        out.append(col)
    result={}
    for i,x in enumerate(levels):
        v=[F(row[i],S) for row in out]
        v[-1]+=F(1,1<<182)
        result[x]=[sr(z) for z in (v if full else v[:34]+[sum(v[34:])])]
    return result
def large():
    a=(root/'caprange.txt').read_text().splitlines()
    assert a[2].startswith('beyond 160 ')
    steps=[(j,h,h//2-28) for j,h,*_ in (map(int,line.split()) for line in a[5:]) if j>=2048]
    assert steps[0][:2]==(2048,116) and steps[-1][:2]==(65536,1184)
    r=F(len(steps),1<<28)+F(1,1<<30)
    assert r<F(1,1<<23)
    print('large steps J:power',*(f'{x}:{z}' for x,h,z in steps),'tail power',50,'charge',r)
    return r
@lru_cache(None)
def earlier():
    raw=ledger(35)
    sm,span=prefix()
    p=[[sq(sm[c]),F(0)]+[span(c,s,s+1) for s in range(2,35)] for c in range(4)]
    return [sr(raw[i][1]) for i in range(35)],p
def pay(v,r):
    u,p=earlier()
    assert len(v)==35
    C=F(34158390296083964,10**18)
    z=sum(x*x+2*x*y for x,y in zip(v,u))
    mix=sr(sum((x+y)**2 for x,y in zip(v,u)))
    f=lambda k:z+2*(r+F(k,10**8))*mix+(r+F(k,10**8))**2
    l=-1;h=10**8
    while l+1<h:
        m=(h+l)//2
        if f(m)<=C:l=m
        else:h=m
    assert f(l+1)>C and (l<0 or f(l)<=C)
    direct=[]
    for c in range(4):
        y=[(p[c][0]+sr(v[0]**2+v[1]**2))**2,F(0)]+[(p[c][i]+v[i])**2 for i in range(2,35)]
        t,e,all0=dual(y,0)
        m,j,q=dual(y,2)
        new=a+sq(all0+e+t+b*b+2*b*sq(j+q+m))+A+r
        k=ceil((F(1,5)-new)*10**8)-1
        assert new+F(k,10**8)<F(1,5)<=new+F(k+1,10**8)
        direct.append((max(-1,k),up(new,15)))
    return [l,*[x for x,_ in direct]], [up(z,15),up(mix,15),*[y for _,y in direct]]
def ladder(k):
    return [(1<<max(i-1,0),max(x for x in levels if x<=k+64*i)) for i in range(1+(2048-k)//64)]
def mass(A,idx):
    return [sum(x*A[j][s] for x,j in idx) for s in range(35)]
def printline(label,v,r):
    av,values=pay(v,r)
    print(label,up(sr(sum(x*x for x in v)),18),*av,*values)
def main(u,mode=0):
    d=data(u,mode)
    print(f'couple{mode}' if mode else 'ordcap',u,len(levels),len(ranges)-1)
    h=large()
    print('base U upper x1e18',up(sr(sum(x*x for x in earlier()[0]))))
    print('profile norm x1e18, residual T and (12) x1e8, z mix new x1e15')
    printline('base',[F(0)]*35,0)
    for j in levels:
        if j<64:continue
        printline(f'step{j}',d[j],0)
    for j in levels:
        if not 64<=j<=256:continue
        v=mass(d,ladder(j))
        printline(f'grow{j}',v,h)
    print('U x1e18',*map(up,earlier()[0]))
    for j in (88,96,112,128,160,192):
        print('bands',j,*map(up,mass(d,ladder(j))))
if __name__=='__main__':main(*map(int,sys.argv[1:]))
