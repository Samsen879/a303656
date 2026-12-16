#!/usr/bin/env python3
"""Replay from here: python3 -I -B code/trace_cover.py > .work/traces.csv && cmp .work/traces.csv code/receipts/traces.csv"""
from fractions import Fraction as F
from pathlib import Path
from math import prod, lcm, gcd, isqrt
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from energy import fk

def crt(*pairs):
    a,n=0,1
    for mod,r in pairs:
        a+=n*((r-a)*pow(n,-1,mod)%mod)
        n*=mod
    assert 0 <= a < n and gcd(a,n)==1
    return a,n

def order(x,p,n):
    assert pow(x,n,p)==1 and all(pow(x,n//q,p)!=1 for q in fk.factorize(n))
    return pow(x,(n+1)//2,p)

primes={}
def add(p,tag,*pairs):
    assert p>3 and p%4==3 and p<=10**7
    assert all(p%i for i in range(2,isqrt(p)+1))
    h,g=fk.periods(p)
    x,y=order(9,p,h),order(25,p,g)
    assert x*x%p==9%p and y*y%p==25%p
    a,n=crt(*pairs)
    if tag=="H":
        assert n==h
        z=(1+pow(x,a,p))%p
    elif tag=="V":
        assert n==g
        z=(1+pow(y,a,p))%p
    else:
        assert p==7 and h==g==n==3 and x==4 and y==2
        z=6
    assert z and z!=2
    v=primes.setdefault(p,[h,g,z,{}])
    assert v[:3]==[h,g,z] and tag not in v[3]
    v[3][tag]=a

add(7,"D",(3,1))
add(11,"H",(5,4))
add(19,"H",(9,1))
add(271,"H",(3,2),(5,1))
add(547,"H",(7,1))
add(71,"H",(5,2),(7,2))
add(43,"H",(3,1),(7,3))
for i,p in enumerate((211,1051,24151,3369031),3):
    add(p,"H",(3,2),(5,2),(7,i))
for i,p in enumerate((127,883),4):
    add(p,"H",(9,4),(7,i))
add(631,"H",(9,4),(5,2),(7,6))
for i,p in enumerate((3511,4591,487891)):
    add(p,"H",(5,2),(27,7+9*i))
for i,p in enumerate((23,67,3851),1):
    add(p,"H",(11,i))
for i,p in enumerate((25411,176419),4):
    add(p,"H",(3,2),(11,i))
add(659671,"H",(5,3),(11,6))
for i,p in enumerate((331,991,4951,1286011),7):
    add(p,"H",(3,2),(5,3),(11,i))
for i,p in zip((4,7),(387631,755551)):
    add(p,"H",(9,i),(5,3))
for i,p in enumerate((151,8951,391151)):
    add(p,"H",(25,1+5*i))
for i,p in enumerate((2551,26251)):
    add(p,"H",(3,1),(25,16+5*i))
add(19,"V",(9,7))
add(31,"V",(3,2))
add(5167,"V",(9,1))
for i,p in enumerate((163,487,4159)):
    add(p,"V",(27,4+9*i))
assert len(primes)==39
print("p,h,g,z,H_res,V_res,D_units")
for p,(h,g,z,r) in sorted(primes.items()):
    print(p,h,g,z,r.get('H',''),r.get('V',''),'1|2' if 'D' in r else '',sep=',')

def hit(p,A,B):
    h,g,z,_=primes[p]
    return (pow(9,(A*pow(2,-1,h))%h,p)+pow(25,(B*pow(2,-1,g))%g,p))%p==z

def mass(d,m):
    return prod(F(max(m-e,0),m) for e in d.values())

def test(tag):
    chosen=[p for p,v in primes.items() if tag in v[3]]
    H,G=(lcm(*(primes[p][i] for p in chosen)) for i in (0,1))
    modulus,zero=(H,G) if tag!='V' else (G,H)
    axes={'H':(1,0),'V':(0,1),'D':(1,1)}[tag]
    rows={}
    for t in range(modulus):
        if gcd(t,modulus)>1: continue
        hits=tuple(p for p in chosen if hit(p,axes[0]*t,axes[1]*t))
        assert hits
        if tag!='D':
            assert hits==tuple(p for p in chosen if t%primes[p][tag=='V']==primes[p][3][tag])
        rows[hits]=rows.get(hits,0)+1
    d=fk.factorize(zero)
    assert prod(q**e for q,e in d.items())==zero
    print(tag,len(chosen),modulus,zero,d,sum(d.values()),sum(rows.values()),"unique",sum((p,) in rows for p in chosen),file=sys.stderr)
    for target in (F(1,2),F(999,1000)):
        a,b=1,1
        while mass(d,b)<=target: b*=2
        while a+1<b:
            i=(a+b)//2
            if mass(d,i)>target:b=i
            else:a=i
        print("M above",target,b,file=sys.stderr)
    return H,G
dims=[test(t) for t in "HVD"]
L=lcm(*(v for pair in dims for v in pair))
print("L",L,fk.factorize(L),file=sys.stderr)
for A,B in [(0,0),(1,8)]:
    assert not any(hit(p,A,B) for p in primes)
    print("avoider",A,B,file=sys.stderr)
