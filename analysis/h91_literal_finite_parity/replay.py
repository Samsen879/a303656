#!/usr/bin/env python3
from argparse import ArgumentParser
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
from runpy import run_path

P3074 = "f605a9efebfbeb784f54cfe3014c35cdfb21bc86fb1ca04282e95f7d1e692f41"
L, U = -332904757, 333015868

def W(z):
    return 100*z**4 + 36*z*z + 5

def mul(x, y, q):
    a,b = x
    c,d = y
    return (a*c+250*b*d)%q,(a*d+b*c)%q

def pell(n, q):
    out, step = (1,0), (39480499,2496966 if n>=0 else -2496966)
    n = abs(n)
    while n:
        if n & 1:
            out = mul(out,step,q)
        step = mul(step,step,q)
        n //= 2
    return out

def join(a,m,b,n):
    d = gcd(m,n)
    if (b-a)%d:
        return None
    q = n//d
    j = ((b-a)//d)*pow(m//d,-1,q)%q if q > 1 else 0
    return a+m*j, m*q

def reconstruct_rows(raw, R, M):
    rows = {}
    for p,tbl in raw.items():
        roots = [(a,m) for a,m,c in tbl if c < 0]
        T = roots[0][1]
        assert all(m==T for a,m in roots)
        A = {a for a,m in roots}
        assert len(A)==len(roots)
        J = []
        for a in sorted(A):
            b = next_lift(p,a,T,1,R,M)
            assert b%T==a
            J.append(b)
        stored = {a for a,m,c in tbl if c>0 and m==T*p}
        if p in (839,25799):
            assert set(J)==stored
        else:
            assert not stored
        rows[p] = (T,A,set(J))
    return rows

def depth_two_components(rows):
    periods = {p:T*p for p,(T,A,J) in rows.items()}
    unresolved=set(rows)
    out=[]
    while unresolved:
        labels={min(unresolved)}
        period=periods[min(unresolved)]
        while True:
            add={p for p in unresolved-labels if gcd(period,periods[p])>1}
            if not add:
                break
            labels.update(add)
            period=lcm(period, *(periods[p] for p in add))
        unresolved.difference_update(labels)
        terms = {(0,1):1}
        for p in sorted(labels):
            T,A,J=rows[p]
            atoms=[(0,1,1)]+[(a,T,-1) for a in A]+[(b,p*T,1) for b in J]
            nxt=defaultdict(int)
            for (a,m),c in terms.items():
                for b,n,d in atoms:
                    v=join(a,m,b,n)
                    if v is not None:
                        nxt[v]+=c*d
            terms={v:c for v,c in nxt.items() if c}
        loss={v:-c for v,c in terms.items()}
        loss[0,1]=loss.get((0,1),0)+1
        assert all(period % m == 0 for _,m in loss)
        out.append((period,1,loss))
    assert len(out)==92
    return out

def count_class(a,m,lo,hi):
    return (hi-a)//m - (lo-1-a)//m

def next_lift(p,a,m,e,R,M):
    h,q=p**e,p**(e+1)
    at=pell(2*(R+M*a),q)
    step=pell(2*M*m,q)
    assert tuple(t%h for t in step)==(1,0)
    f=W(at[1])%q
    g=W(mul(at,step,q)[1])%q
    assert f%h==g%h==0
    slope=((g-f)//h)%p
    assert gcd(slope,p)==1
    b=a+m*((-(f//h)*pow(slope,-1,p))%p)
    assert W(pell(2*(R+M*b),q)[1])%q==0
    return b

def parity_correction(rows,lo,hi,R,M):
    candidates=set()
    classes=Counter()
    multiplicity=Counter()
    for p,(T,A,J) in rows.items():
        for a in sorted(J):
            if not count_class(a,T*p,lo,hi):
                continue
            b=next_lift(p,a,T*p,2,R,M)
            n=count_class(b,T*p*p,lo,hi)
            if not n:
                continue
            classes[p]+=1
            multiplicity[p]+=n
            c=next_lift(p,b,T*p*p,3,R,M)
            assert count_class(c,T*p**3,lo,hi)==0
            candidates.update(b+T*p*p*j for j in range((lo-1-b)//(T*p*p)+1,(hi-b)//(T*p*p)+1))
    already={k:sorted(p for p,(T,A,J) in rows.items() if k%T in A and k%(T*p) not in J)
             for k in sorted(candidates)}
    return len(candidates),sum(not v for v in already.values()),classes,multiplicity,{k:v for k,v in already.items() if v}

def main():
    ap=ArgumentParser(); ap.add_argument("s1434", type=Path); ap.add_argument("s3074",type=Path)
    a=ap.parse_args()
    assert sha256(a.s3074.read_bytes()).hexdigest()==P3074
    base=run_path(str(a.s3074))
    comp,density,raw=base["read_components"](a.s1434.resolve())
    ctx=run_path(str(a.s1434/"base_plane_verify.py"))
    R,M=ctx["R"],ctx["M"]
    rows=reconstruct_rows(raw,R,M)
    boolean=depth_two_components(rows)
    width=U-L+1
    weighted=base["window_mean"](comp,L,U)*width
    for lo,hi,upper_known,expected in [(L,U,586413643,586413615),(-335174675,330745950,None,586413690),(-335174676,330745949,None,586413691)]:
        c=base["window_mean"](boolean,lo,hi)*(hi-lo+1)
        assert c.denominator==1
        upper=int(c)
        if upper_known is not None: assert upper==upper_known
        count,correction,classes,byp,already=parity_correction(rows,lo,hi,R,M)
        actual=upper-correction
        assert actual==expected
        if lo==L:
            assert (count,correction,sum(classes.values()))==(30,28,10)
            assert byp=={823:19,839:5,1439:2,2203:1,3547:2,3947:1}
            assert 6163 in already[324444950] and 2203 in already[-2165118] and len(already)==2
            amount=actual-weighted
            assert amount.numerator*10**15//amount.denominator == 853087515893473
        else:
            assert actual < width*density
        print(lo,hi,upper,count,correction,actual)
    p=15139
    assert W(pell(2*(R+M*330745950),p*p)[1])%(p*p) == 4491*p
    assert all(-335174676%T not in A for T,A,J in rows.values())
    print("Exact literal parity and adjacent endpoint controls passed.")

if __name__=="__main__":
    main()
