#!/usr/bin/env python3
"""Replay in wall-20261223: python3 -I -B -S code/haar_tree.py"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import prod, gcd
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk, root, points

X=10**11
Q=31
CUT=15
used=set()
sha=sha256()


def record_stream(d,sign):
    """Only different inert primes, selected by the native signs."""
    p0=X+1+(-X)%d
    while p0%60!=(47 if sign==-1 else 59):
        p0+=d
    for p in range(p0,2*X+1,d*60):
        if p in used or not fk.is_inert(p):
            continue
        if any((q**k)**1000>X**453 for q,k in fk.factorize(p-1).items()):
            continue
        if min(fk.periods(p))**100<=p**49:
            continue
        assert pow(3,(p-1)//2,p)==1 and pow(5,(p-1)//2,p)==sign%p
        w=root(p,d)
        # Distinct nonzero differences up to simultaneous multiplication.
        if len({pow(pow(w,i,p)-1,d,p) for i in range(1,d)})!=d-1:
            continue
        used.add(p)
        yield p,w


def line(p,x,y,z,d):
    h,g,L=points(p,(0,1),z,(x,y))
    assert d%h==d%g==0 and h>1 and g>1
    lift={((2*a)%h+h*i,(2*b+1)%g+g*j)
          for a,b in L for i in range(d//h) for j in range(d//g)}
    assert len(lift)==d*d*len(L)//(h*g)
    return h,g,lift


def build():
    direct,patch=record_stream(Q,-1),record_stream(Q,1)
    B=Counter()
    for t in range(1,CUT+1):
        p,w=next(direct)
        x=pow(w,t,p)
        h,g,S=line(p,x,p-w,0,Q)
        assert h==g==Q and S=={(a,t*a%Q) for a in range(Q)}
        B.update(S)
        sha.update(f"{p},{x},{p-w},0,{x}\n".encode())
    for t in range(1,Q):
        p,w=next(patch)
        z=(pow(w,t,p)+1)%p
        h,g,S=line(p,w,w,z,Q)
        assert h==g==Q and z and S=={(t,0),(0,t)}
        B.update(S)
        sha.update(f"{p},{w},{w},{z},{w}\n".encode())
    assert len(B)==(CUT+2)*(Q-1)+1
    children=[x for x in fk.primes_upto(500) if x>Q][:Q-CUT-1]
    energy=F()
    pos_energy=F()
    avoid=F()
    for a0,q in enumerate(children,CUT+1):
        D=Q*q
        stream=record_stream(D,-1)
        neg,pos=Counter(),Counter()
        for s in range(q+1):
            u,v=(1,s) if s<q else (0,1)
            p,w=next(stream)
            x=pow(w,q*a0+Q*v,p)
            y=pow(w,q+Q*u,p)
            x1=pow(w,q*a0+Q*(v if not u*v else 1),p)
            sha.update(f"{p},{x},{p-y},0,{x1}\n".encode())
            h,g,S=line(p,x,p-y,0,D)
            hn,gn,T=line(p,x1,p-y,0,D)
            assert (h,g)==(hn,gn)==(Q*(q if v else 1),Q*(q if u else 1))
            for L,j,ct in ((S,v,neg),(T,v if not u*v else 1,pos)):
                assert len(L)==D
                assert all((a0*a-b)%Q==0 and (j*a-u*b)%q==0 for a,b in L)
                # Counts of every named lower state at z=0.
                low=Counter((a%Q,b%Q) for a,b in L)
                assert low=={(a,a*a0%Q):q for a in range(Q)}
                block={(a%q,b%q) for a,b in L}
                assert len(block)==q
                ct.update(block)
            # All z and parities: x is changed by a unit power fixing mod Q.
            k=1+Q*(((pow(v,-1,q)-1)*pow(Q,-1,q))%q) if u*v else 1
            assert k%Q==1 and k%q and pow(x,k,p)==x1
        assert len(neg)==q*q and neg[0,0]==q+1
        assert len(pos)==3*q-2
        energy+=F((q+1)**2,Q*q*q)
        pos_energy+=F(len(pos)**2,Q*q**4)
        for a in range(1,Q):
            assert (a,a*a0%Q) not in B
        avoid+=F((Q-1)*(q*q-len(pos)),Q**2*q**2)
    assert len(B)+len(children)*(Q-1)==Q**2 and avoid>0
    root_sum=F(CUT,Q)+F(2*(Q-1),Q**2)
    first=F(4,3)*(root_sum**2+(Q-1)*(F(2,Q**3)-F(4,Q**4)))
    assert first+energy<F(901,1000)
    assert (1-first)**2>F(4,3)*energy**2 and first+F(4,3)*energy>1
    # Upper bound on the weakened price at theta=1/2.
    assert (F(978,1000)-first)**2>F(4,3)*energy**2 and first<F(978,1000)
    assert first+sum(F(81,q*q) for q in children)<F(764,1000)
    alpha=F(len(B),Q**2)
    b=(alpha-F(1,4))*F(4,3)
    per_origin=b/len(B)
    actual=F(4,3)*alpha**2+1-b+len(children)*per_origin
    total=b+1-b+len(children)*per_origin
    assert total>1 and actual>=total
    print("rows",len(used),"range",min(used),max(used),"digest",sha.hexdigest())
    print("root",len(B),"of",Q**2,"terminal",children)
    print("charges",float(first),float(energy),float(first+energy),float(first+F(4,3)*energy))
    print("real quadratic",actual,"real positive",total,"first hit 1")
    print("positive Haar avoid",float(avoid),"positive terminal Haar square",float(pos_energy))
    return energy


def branch_counts():
    """Small separate test of the extension step conditional on a fixed root."""
    primes=iter(p for p in fk.primes_upto(10000) if p>=5)
    rows=[]
    level=[[]]
    depth=4
    for t in range(depth,0,-1):
        nxt=[]
        for path in level:
            q=next(primes)
            m=1+(2*q+t)//(t+1)
            for k in range(q+1):
                u,v=(1,k) if k<q else (0,1)
                z=(v-1)//3*3+1 if u*v and k<m else v
                branch=path+[(q,u,v,z)]
                if k<m:
                    rows.append(branch)
                else:
                    nxt.append(branch)
        level=nxt
    assert not level
    mass=sum(1/F(prod(a[0] for a in branch)) for branch in rows)
    assert 1<=mass<2
    total=0
    for i in range(13):
        for j in range(-12,13):
            if gcd(i,j)!=1:
                continue
            for k in (2,3):
                count=Counter()
                for path in rows:
                    e=prod(x[0] for x in path if (i*x[k]+j*x[1])%x[0])
                    count[e]+=1
                assert all(n<=depth*(1 if k==2 else 3)*e for e,n in count.items())
                total+=1
    print("branch count",depth,"levels",len(rows),"endpoints",total,"tests")


def profiles():
    for n in (2,5,8,32,101,1024):
        # Optimal stopping comparison by finite backward recurrence with
        # each v rounded down.  Explicit schedule a_t=2/(t+1).
        v=F(1)
        for _ in range(n-1):
            v=(v-v*v/4)
            v=F(v*10**15//1,10**15)
        E=sum(F(t*(t+1),n*(n+1))*F(2,t+1)**2 for t in range(1,n+1))
        assert v<=E<=F(4,n+1)
        print("length",n,"normalized optimal lower",float(n*v),"upper",float(n*E))
    # Equality in the undiminished factor at arbitrary rational schedules.
    for factors in [[],[F(4,3)],[F(9,8),F(6,5),F(3,2)]]:
        rem=infl=F(1)
        charge=F()
        for g in factors+[F(2)]:
            delta=1-1/g
            a=2*delta
            charge+=rem*infl*a*a/(4*delta*(1-delta))
            rem*=1-a
            infl*=g
        assert charge==1 and rem==0
        print("last inflation",prod(factors),"exact cost",charge)


if __name__=="__main__":
    profiles()
    branch_counts()
    build()
    print("PASS")
