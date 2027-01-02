"""Here: python3 -I -B -S code/joincheck.py"""
from collections import Counter
from math import lcm,gcd
from fractions import Fraction as F
from pathlib import Path
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from angleverify import root,direct,base,cuts,booked
from moments import fk,fac

def z28(D,k):
    x=k*k<<84
    S=1<<28
    if k*k>D:return S+1
    a=0;b=S
    while b>a+1:
        t=(a+b)//2
        if t**3*D<x:a=t
        else:b=t
    assert a**3*D<x<=b**3*D
    return b

def check(n):
    test='_test' if n==1 else ''
    before={int(r[1]):list(map(int,r[2:])) for r in csv.reader(open(root/f'apairs_{n}_4_11{test}.csv')) if r[0]=='slice'}
    rows=iter(csv.reader(open(root/f'joinscan_{n}.csv')))
    assert next(rows)==['joinscan',str(n),str(1<<28)]
    ref=booked(n) if n>1 else None
    ex=set();s=0;count=0;pa=0
    summary=[]
    print('blocks',n)
    for kind,*rest in rows:
        i,*v=map(int,rest)
        assert i==s
        if kind=='example':
            q,D,m,T,h,ok,*vals=v
            assert cuts[s]<=q<cuts[s+1] and 2<=m<=128 and len(vals)==2*m and D not in ex
            ex.add(D)
            P=vals[::2];K=vals[1::2]
            assert P==sorted(set(P)) and P[-1]<=n<<31
            for p,k in zip(P,K):
                assert base(p)==(q,D) and k==D//gcd(*fk.periods(p))
            assert sum(z28(D,k) for k in K)==T
            assert ok==(D>300001 and 16*m*T<=1<<28)
            cnt=[]
            for l in fac(D):
                if l<=251 or l==q:continue
                c=Counter(direct(p,D,l) for p in P)
                cnt.append(sum(x*(x-1) for x in c.values()))
            assert max(cnt,default=0)==h
            count+=m;pa+=ok
            continue
        assert kind=='row'
        labels,d,rep,pairs,n0,small,probes,tying,hit,mx,t,u,hitpa,hpaN,improved,wt,mx2,easy=v
        assert labels-d==n0-rep and n0>=2*rep and rep>=t>=hitpa and mx>=mx2
        assert rep>=small and t+small<=rep and t>=improved>=t-hitpa and easy<=t
        assert hit>=hitpa and n0>=u>=hpaN>=hitpa*2
        assert t>=0 and u>=2*t and u+2*hitpa<=wt<=2*u
        if ref:assert ref[s]==labels
        if s>=4:
            prev=before[s]
            assert [labels,d,rep,pairs,probes,hit,tying,mx]==[prev[k] for k in (0,2,3,4,6,7,8,9)]
        else:assert probes==hit==tying==0
        part=[rep,n0,small,t,u,easy,improved,hitpa,wt]
        print('row',s,*part)
        summary.append(part);s+=1
    assert s==11
    print('subtotal s4..10',*map(sum,zip(*summary[4:])))
    print('total',*map(sum,zip(*summary)))
    print('examples',len(ex),count,pa,'PASS')

if __name__=='__main__':
    check(1);check(2048)
