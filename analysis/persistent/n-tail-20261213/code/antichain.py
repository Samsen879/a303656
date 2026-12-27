#!/usr/bin/env python3
"""Here: python3 -I -B -S code/antichain.py code/receipts/anti*.csv"""
from collections import Counter,defaultdict
import csv
from math import gcd,isqrt,lcm,prod,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,direct,fk

MOD=(1000000007,1000000009)
Y=10**7

def raw_rows(path):
    with open(path) as f:
        r=csv.reader(f)
        assert next(r)==('H,s,t,Y,count,sum,a_bits,b_bits,a1,a2,b1,b2,c_bits,c1,c2,cofactor').split(',')
        for line in r:
            assert len(line)==16 and int(line[3])==Y
            yield tuple(map(int,line))

def frontier(H,s,t):
    # Locate maximal odd elements in the divisibility order by marking divisors.
    good=bytearray(H+1)
    for i in range(1,H+1,2):
        good[i]=int((s<0 or i%3!=0) and (t>0 or i%5!=0))
    a=[i for i in range(1,H+1,2) if good[i] and not any(good[i+i::i])]
    covered=bytearray(H+1)
    for i in a:covered[i]=1
    for i in range(1,H+1,2):assert bool(good[i])==bool(any(covered[i::i]))
    return a

def approx(lo,hi,k):
    # Enclose between lo*2^k and hi*2^k.
    d=max(0,hi.bit_length()-160)
    return lo>>d, (hi+(1<<d)-1)>>d, k+d

def bits(Q,z,a):
    l=u=r=w=1
    j=k=prev=0
    for e in a:
        v=Q**(e-prev);prev=e
        l,u,j=approx(l*v,u*v,j)
        if j:lower,upper=l-int(z>0),u+int(z<0)
        else:lower,upper=l-z,u-z
        r,w,k=approx(r*lower,w*upper,k+j)
    assert r>0 and r.bit_length()==w.bit_length()
    return r.bit_length()+k

def residue(Q,z,a,m):
    y=1
    for e in a:y=(y*(pow(Q,e,m)-z))%m
    return y

def fit(p,h,g,s,t):
    return (h%2 and g%2 and pow(3,h,p)==s%p and pow(5,g,p)==t%p and
            (s<0 or (h*g)%3!=0) and (t>0 or (h*g)%5!=0))

def small(limit):
    # Independent sieve of small prime powers, including split primes.
    table=defaultdict(list)
    for p in fk.primes_upto(Y):
        if p<=5:continue
        h=fk.order(9,p)
        if h>limit or h%2==0:continue
        g=fk.order(25,p)
        if g>limit or g%2==0:continue
        s=1 if pow(3,h,p)==1 else -1
        t=1 if pow(5,g,p)==1 else -1
        if fit(p,h,g,s,t):table[s,t].append((p,h,g))
        else:assert not fk.is_inert(p)
    return table

def totals(a,H):
    z=bytearray(H+1)
    for i in a:z[i]=1
    return [0]+[sum(z[i::i]) for i in range(1,H+1)]

def vp(p,Q,z,n,c):
    if p==2:
        e=0;d=Q-z
        while d%2==0:d//=2;e+=1
        return e*c[1]
    e=1;power=p*p
    while pow(Q,n,power)==z%power:e+=1;power*=p
    out=e*c[n]
    n*=p
    while n<len(c):out+=c[n];n*=p
    return out

def divvy(N,Q,z,H):
    # Recover the exact order before factoring anything. Lift every detected
    # prime to its entire power in N even when that power does not divide Q^n-z.
    t=Q
    for n in range(1,H+1,2):
        if N==1:break
        d=gcd(N,t-z)
        if d>1:
            U=N
            while d>1:
                N//=d
                d=gcd(N,d*d)
            yield n,U//N
        t=t*Q*Q%N
    assert N==1

def factors(K,s,t,H):
    table={}
    for h,U in divvy(K,3,s,H):
        for g,V in divvy(U,5,t,H):
            f=fk.factorize(V)
            assert prod(p**e for p,e in f.items())==V
            for p,e in f.items():
                # No reliance on a Miller-Rabin bound. Certify every candidate by trial.
                assert p not in table and p>Y and p%2 and p<10**14
                assert all(p%d for d in range(3,isqrt(p)+1,2))
                assert fk.order(9,p)==h and fk.order(25,p)==g and fit(p,h,g,s,t)
                assert (p-1)%(2*lcm(h,g))==0
                if p%4==3:assert fk.is_inert(p) and fk.periods(p)==(h,g)
                table[p]=(h,g,e)
    assert prod(p**e for p,(h,g,e) in table.items())==K
    return table

def audit(row,table):
    H,s,t,_,n,T,x,y,x1,x2,y1,y2,b,r1,r2,K=row
    assert 7<=H<=115001 and abs(s)==abs(t)==1
    a=frontier(H,s,t)
    assert len(a)==n and sum(a)==T and bits(3,s,a)==x and bits(5,t,a)==y
    for q,u,w in [(3,s,(x1,x2)),(5,t,(y1,y2))]:
        assert tuple(residue(q,u,a,m) for m in MOD)==w
    c=totals(a,H)
    big=factors(K,s,t,H)
    def both(p,h,g):
        return min(vp(p,3,s,h,c),vp(p,5,t,g,c))
    V=2**both(2,1,1)
    for p,h,g in table[s,t]:
        if max(h,g)<=H:
            e=both(p,h,g);assert e>0
            V*=p**e
    for p,(h,g,e) in big.items():
        assert e==both(p,h,g)
    C=V*K
    assert C.bit_length()==b and tuple(C%m for m in MOD)==(r1,r2)
    if H<=2601:
        A=prod(3**i-s for i in a)
        B=prod(5**i-t for i in a)
        assert gcd(A,B)==C
    print('row',H,s,t,'factors',len(big),'inert',sum(p%4==3 for p in big),'max',max(big,default=None))
    return big

def main(args):
    rows=[row for path in args for row in raw_rows(path)]
    table=small(max(row[0] for row in rows))
    allrows=defaultdict(dict);union={}
    for row in rows:
        H,s,t=row[:3]
        assert (s,t) not in allrows[H]
        data=audit(row,table)
        for p,(h,g,e) in data.items():
            assert union.setdefault(p,(h,g,s,t))==(h,g,s,t)
        allrows[H][s,t]=data
    for H,part in sorted(allrows.items()):
        for (s,t),sub in part.items():
            assert set(sub)=={p for p,(h,g,r,u) in union.items() if max(h,g)<=H and (s,t)==(r,u)}
        if len(part)<4:continue
        L=[(p,h,g) for p,(h,g,s,t) in union.items() if p%4==3 and max(h,g)<=H]
        vals=[Cell(h,g) for p,h,g in L]
        rounds=Counter(v.ell for v in vals)
        B=direct(Counter(vals))
        print('H<=',H,'inert',len(L),'equal',sum(h==g for p,h,g in L),
              'H<D',sum(max(h,g)<lcm(h,g) for p,h,g in L),'rounds',len(rounds),
              'ordered',sum(n*(n-1) for n in rounds.values()),'max p',max(L,default=None),
              'max D',max((x.D for x in vals),default=None),'B*10^18',int(B*10**18),ceil(B*10**18))
        diff=sorted((p,h,g,lcm(h,g)) for p,h,g in L if lcm(h,g)>300001)
        print('D>300001',len(diff),'p>4e9 among these', [z for z in diff if z[0]>4*10**9])

if __name__=='__main__':
    assert __debug__
    main(sys.argv[1:])
