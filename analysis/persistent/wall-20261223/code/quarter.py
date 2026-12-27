#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/quarter.py"""
from collections import Counter
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from packing import parts, prefix

# eps=1/1000, xi=eps**4.  Multiply all weights by D*sum(input).
D = 10**12
E = 10**9


def split(ids,x,theta,sigma):
    order = ids[::-1]
    dust = [i for i in order if x[i] <= sigma]
    atoms = [i for i in order if x[i] > sigma]
    t = sum(x[i] for i in dust)
    if t >= theta:
        return prefix(dust,x,theta), None
    # Every r-element sliding sum. If adjacent values straddle the
    # forbidden interval, their difference would have to exceed sigma.
    for r in range(1,len(atoms)+1):
        val = sum(x[i] for i in atoms[:r])
        if val > theta+sigma:
            break
        for j in range(len(atoms)-r+1):
            if j:
                val += x[atoms[j+r-1]]-x[atoms[j-1]]
            if val+t >= theta:
                assert val <= theta+sigma
                head = atoms[j:j+r]
                if val<theta:
                    head += prefix(dust,x,theta-val)
                return head, None
    return None,(atoms,dust,t)


def choose(x,theta,eps,xi):
    total = sum(x)
    q = x[0]
    delta = total-4*theta
    ids = list(range(len(x)))
    if q <= eps:
        a = prefix(ids,x,theta)
        b = prefix(ids[len(a):],x,theta)
        return a,b,0,"tiny"
    if q>=theta:
        return [0],prefix(ids[1:],x,theta),q,"one"
    assert q<theta
    high = 0
    for i,y in enumerate(x):
        high += y
        if total-high <= high+3*y-xi:
            break
    low = total-high
    sigma = low-2*theta
    assert 2*sigma > y+delta-xi and 2*sigma <= 3*y+delta-xi
    rest = ids[i+1:]
    a, meta = split(rest,x,theta,sigma)
    if a:
        b = [j for j in rest if j not in a]
        return a,b,y,"split"
    atoms,dust,t = meta
    assert len(atoms)%2 == 1 and y>sigma>delta-xi
    L = len(atoms)//2
    assert L>=1 and sum(x[j] for j in atoms[-L:])+t < theta
    assert sum(x[j] for j in atoms[:L+1]) > theta+sigma
    a = atoms[:L+1]
    r = sum(x[j] for j in a)-theta
    z = x[atoms[L+1]]
    assert 2*r <= sigma+z-t-xi
    g = sigma-delta
    cap = max(delta-t+3*z-xi,4*eps+2*q-2*xi)-2*r
    assert cap >= 2*z-g and cap+g > q
    h = 0
    for k in range(i+2):
        if k:
            h += x[k-1]
        for e,b in [(h,ids[:k]),(high-h,ids[k:i+1])]:
            if 2*theta<=2*e<=2*theta+cap:
                return a,b,z,"upper"
            if theta-g<=e<=theta and 2*(theta-e)>=g:
                assert z>=theta-e
                return a,b+[atoms[L+1]],z,"balance"
    raise AssertionError(x)


def allocate(arr,shrink=0):
    m = sum(arr)
    x = [i*(D-E*shrink) for i in arr]
    e,xi = E*m,m
    q = x[0]
    theta = D*m//4-e
    assert 50*q <= 23*D*m and x == sorted(x,reverse=True)
    if q<theta and any(v-u<2*xi and u>=e for v,u in zip(x,x[1:])):
        return "tie"
    a,b,z,case = choose(x,theta,e,xi)
    a = prefix(a,x,theta)
    b = prefix(b,x,theta)
    assert len(set(a+b))==len(a+b)
    aa,bb = (sum(x[i] for i in group) for group in (a,b))
    s = aa+bb
    assert theta<=min(aa,bb)<=max(aa,bb)<=2*theta
    if s<=m*D//2:
        return case+"/2"
    assert q>=e
    # PREFIX (V3), 3*gamma = xi/2
    assert 2*s + xi <= m*D+3*q
    if s<=m*D//2+q-xi:
        return case+"/clip"
    ch = sum(y for i,y in enumerate(x) if i not in a+b and y>=z)
    assert z>=xi and s<=ch+3*z-xi, (arr,case,s,ch,z)
    ten_grid = (10*z//xi)*xi
    assert 10*s <= 10*ch+3*ten_grid-5*xi
    if s<=max(m*D//2+q,(3+int(0 not in a+b))*q)-xi:
        return case+"/top"
    return case+"/early"


def jitter(x):
    # Equal input entries are deliberately separated. The relative
    # perturbations are much smaller than the fixed epsilon.
    return [u*10**6+(len(x)-j) for j,u in enumerate(x)]


def main():
    for n in (36,48,56):
        C = Counter()
        for raw in parts(n,23*n//50):
            kind = allocate(jitter(raw),int(n==48))
            C[kind]+=1
            if kind.startswith(('balance/','upper/')):
                print('witness',n,raw,kind,flush=True)
        print("grid",n,sum(C.values()),dict(sorted(C.items())),flush=True)
    for count in (5,9,13,17,21,49,57,99,201,401,501,1009):
        x = [1]*count
        print("equal then split",count,allocate(jitter(x)))


if __name__=="__main__":
    main()
