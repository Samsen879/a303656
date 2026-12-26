"""Here: python3 -I -B -S code/needle.py code/receipts/needle_0_64_12.csv"""
from pathlib import Path
from math import gcd,lcm,ceil,prod
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk,logbounds
ps=3,5,7
D0=3**20*35
def lattice(lo,hi):
    ds=set()
    b=35
    for i in range(1,hi):
        b*=3
        if i<20:continue
        for j in range(hi):
            c=b*5**j
            if c>=2**hi:break
            for k in range(hi):
                d=c*7**k
                if d>=2**hi:break
                if d>=2**lo:
                    assert d not in ds
                    ds.add(d)
    return sorted(ds)
def order(p,d,a):
    assert pow(a,d,p)==1
    for l in ps:
        while d%l==0 and pow(a,d//l,p)==1:d//=l
    return d

def gamma16(D,h,g):
    k=D//gcd(h,g)
    if 16*k*k<=D:return 16
    t=16*D//max(h,g)
    a=0;b=t
    while b>a+1:
        m=(a+b)//2
        if m**3*D>=41**3*k*k:b=m
        else:a=m
    return b

def read(path):
    a,b,m=map(int,Path(path).stem.split('_')[1:])
    ds=lattice(a,b);rows={};prev=(0,0)
    for row in csv.DictReader(open(path)):
        D,C,p,h,g=map(int,row.values())
        assert (D,C)>prev and p==2*C*D+1 and C%2 and 1<=C<2**m and D in ds
        prev=(D,C)
        assert p<(D+1)**2 and pow(3,D,p)==p-1 and pow(5,D,p)==1
        assert all(gcd(p,pow(9,D//l,p)-1,pow(25,D//l,p)-1)==1 for l in ps)
        assert order(p,D,9)==h and order(p,D,25)==g and lcm(h,g)==D
        assert p not in rows
        rows[p]=(D,C,h,g)
        if p<2**39:assert fk.periods(p)==(h,g) and fk.top_prime(p)==7
    left={p:r for p,r in rows.items() if p>2**38 and (r[0]>=2**54 or r[1]>127)}
    print('D',len(ds),'candidates',len(ds)*2**(m-1),'success',len(rows),'p<=2^38',sum(p<=2**38 for p in rows),
          'outside first panel+prefix',len(left),'maxC',max(r[1] for r in rows.values()))
    fee=lambda pool:sum(F(gamma16(D,h,g),16*D) for D,C,h,g in pool.values())
    print('up/unit 1e-24 all',ceil(fee(rows)*10**24),'left',ceil(fee(left)*10**24),'over unit',
          sum(gamma16(D,h,g)>16 for D,C,h,g in left.values()),'left C>127',sum(C>127 for D,C,h,g in left.values()))
    if b<=64 and m<=12:
        # Direct small trial, no preliminary sieve and no signed-power shortcut.
        raw=[]
        for d in ds:
            for c in range(1,1<<m,2):
                n=2*c*d+1
                if pow(9,d,n)==pow(25,d,n)==1 and all(gcd(n,pow(9,d//l,n)-1,pow(25,d//l,n)-1)==1 for l in ps):
                    raw.append(n)
        assert set(raw)==rows.keys() and len(raw)==len(rows)
        print('independent unsigned exhaustive PASS')
    return rows

@lru_cache(None)
def reciprocal(d,a,b):
    # Upper bound for d^(-a/b) with an absolute spacing of 2^-128.
    q=2**128;t=q**b;r=d**a
    lo=0;hi=q
    while hi>lo+1:
        m=(lo+hi)//2
        if m**b*r>=t:hi=m
        else:lo=m
    assert lo**b*r<t<=hi**b*r
    return F(hi,q)

def series(a,b):
    # Sum over 3^i 5^k 7^l >=2^96, i>=20,k,l>=1.
    r,s,t=(1/(1-reciprocal(p,a,b)) for p in ps)
    d=D0;z=F();n=0
    while True:
        e=d
        while True:
            g=e
            while g<2**96:g*=3
            z+=reciprocal(g,a,b)*r*(s if d>=2**96 else 1)*(t if e>=2**96 else 1)
            n+=1
            if e>=2**96:break
            e*=7
        if d>=2**96:break
        d*=5
    assert n==320
    print('geometric branches',n,'exponent',a,b)
    return z

def constants():
    assert all(logbounds(p)[0]>=F(m,100)*logbounds(2)[1] for p,m in zip(ps,(158,232,280)))
    assert 6*158*232*280>60000000 and 19*158>3000
    assert 3**5<2**8 and logbounds(2)[0]>F('.693')
    x=F(21,8)*2**19*series(2,3)
    y=F('2.101')*F('8.75')*series(13,60)/(1+F('.45')*96*F('.693'))
    z=F('8.75')*series(1,5)/(1+F('.8')*96*F('.693'))
    assert 2*1000<=2**32
    print('2^20, D^.45, D^.8 upper x 1e15',*(ceil(v*10**15) for v in (x,y,z)))
    assert x<F('3.28e-11') and y<F('.000507') and z<F('.000460')
    assert (F(301,300)**4)**6<2*F(91,100)**6
    v=F(301**4,10*2**50)*F(100,9)+F(1,2**260)
    assert F(301,300)**3/2<F(51,100) and 3*301**3<2**40
    assert v<F('.0000082')
    tail=F(8,5*64*1800)
    total=F('.000507')+F('.000460')+F('.0000082')+tail+F('1e-8')
    assert total<F('.000990')
    print('all C for nonzero x 1e12',ceil(v*10**12),'high j zero',tail,'total x 1e9',ceil(total*10**9))
if __name__=='__main__':
    constants();tables=[read(path) for path in sys.argv[1:]]
    if len(tables)==2:
        assert tables[0]=={p:r for p,r in tables[1].items() if r[0]<2**64 and r[1]<2**12}
        print('agreement on pilot PASS')
