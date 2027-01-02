"""Here: python3 -I -B -S code/repeated.py .work/repeated_50_9.csv"""
import sys,csv
from bisect import bisect_right
from math import gcd,lcm,prod,isqrt
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
from itertools import product
from hashlib import sha256
sys.path.insert(0,str(Path(__file__).resolve().parent))
from resolution import fk,logbounds

def large():
    V=10**60
    l,L=logbounds(V)
    assert 138<l<L<139
    assert 2.7<logbounds(15)[0] and logbounds(15)[1]<F(271,100)
    assert F(109,100)<logbounds(3)[0]<logbounds(3)[1]<F(11,10)
    assert F(69,100)<logbounds(2)[0]
    T=V//(20000*139)
    assert T>1000*139 and 10**4*16000*139**3<V
    assert (100*139+1)+(12*139+1)<114*139
    assert 9*V**24+101*139<10*V**24
    assert 40*150*139*4<V**37
    assert V**150>40*(150*139+1)*V**24
    assert F(8,15)*(1-F(102*139,V**150))>F(1,2)
    assert F(27,V**20)+F(81*V**12,3**(500*139))<F(1,V**18)
    assert F(101*139,2*V**12)+F(3*V**12,V**69)<F(52*138,V**12)
    assert F(104*139,V**10)<F(1,V**8)
    assert 100*V**25<3**(50*138)
    old=F(7,27)*F(13,25)
    loss=F(16,9*V**18)
    assert old-loss>F(134,1000)
    assert (old-loss)*(1-F(101*139*22,V**70))*(1-F(11,V**70))**2>F(13,100)
    assert F(64,225)*(1-F(1,V**18))*(1-F(101*139*22,V**70))*(1-F(11,V**70))>F(28,100)
    assert F(101*139,4*V**12)<F(1,25)
    print("analytic endpoints PASS")

Q=[37,41,43,47,53,59,61,67,71,73]
R=45
H=[t for t in range(R) if gcd(t,R)==1 and t%9 in (1,2)]
B=set(range(1,19))
A=set(range(19,37))
def count(q,E):
    vals={(t*b%q,b) for t in E for b in range(q)}
    assert len(vals)==1+(q-1)*len(E)
    return vals

def exact(n):
    # Independent enumeration of all raw pairs in each local ring.
    assert len(H)==8
    full=[(a,b) for a,b in product(range(R),repeat=2) if any((a-t*b)%R==0 for t in H)]
    units=sum(gcd(a*b,R)==1 for a,b in full)
    assert units==len(H)*24
    print("low hits",len(full),"unit hits",units)
    bad=count(37,B);good=count(37,A)
    assert bad&good=={(0,0)}
    b=F(len(bad),37**2)
    assert b<F(1,2)
    # Check the complete 37-level event, independent of the CRT count.
    lines=Counter()
    D=R*37
    for t in range(D):
        if t%R in H and t%37 in B:
            lines.update((t*y%D,y) for y in range(D))
    assert len(lines)==len(full)*len(bad)
    assert all((a%37,b%37) in bad and any((a-t*b)%R==0 for t in H) for a,b in lines)
    active=F(len(good-bad),37**2-len(bad))
    assert active==F(36,40)
    z=sum((F(len(count(q,range(1,q))),q*q))**2 for q in Q[1:n+1])
    raw=F(len(full),R**2)
    price=raw*(b*b+active*z)
    haar=raw*(b*b+F(len(good),37**2)*z)
    print('activation',raw,'first local',b,'conditional continuation',active)
    print('Haar square',haar,float(haar),'adaptive square',price,float(price))
    assert price>haar and price>F(1,25)
    return price

def verify(path):
    f=Path(path)
    j,n=map(int,f.stem.split('_')[1:]);X=1<<j
    assert 1<=n<=9
    limits=fk.primes_upto(isqrt(X//(R*37))+1)
    counts=Counter();used=set();rows=0;last=(0,0)
    for row in csv.DictReader(f.open()):
        p,d,k,t=map(int,row.values());q=37 if d==R*37 else d//(R*37)
        assert q in Q[:n+1] and d==R*37*(q if q>37 else 1)
        assert last<(q,t) and 0<t<d and gcd(t,d)==1
        last=(q,t)
        assert t%R in H and t%37 in (B if q==37 else A)
        assert X<p<=2*X and p==2*d*k+1 and p%4==3
        assert k>d and k not in used
        used.add(k)
        assert all(k%l for l in limits[:bisect_right(limits,isqrt(k))])
        M=d*k
        for w in (9,25):
            assert pow(w,M,p)==1
            assert all(gcd(pow(w,M//l,p)-1,p)==1 for l in {3,5,37,q,k})
        if counts[q]<12:
            assert fk.is_inert(p) and fk.periods(p)==(M,M)
        assert pow(9,k*t,p)==pow(25,k,p)
        E=k*pow(k,-1,2*d)
        assert E%k==0 and E%(2*d)==1
        u=pow(3,E,p);v=pow(5,E,p)
        assert pow(u,d,p)==p-1 and pow(v,d,p)==1
        assert pow(u,2*t,p)==pow(v,2,p)
        for r in {3,5,37,q}:assert pow(u,2*d//r,p)!=1 and pow(v,2*d//r,p)!=1
        counts[q]+=1;rows+=1
    for q in Q[:n+1]:
        assert counts[q]==144*(q-1 if q>37 else 1)
    print('labels',rows,'bytes',f.stat().st_size,sha256(f.read_bytes()).hexdigest())
    print('counts',sorted(counts.items()))
    exact(n)

if __name__=='__main__':
    large()
    for path in sys.argv[1:]:verify(path)
