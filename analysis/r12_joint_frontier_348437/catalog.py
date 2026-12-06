from array import array
from collections import Counter, defaultdict
from math import gcd, isqrt

LIMIT = 5_000_000

def sift(n):
    a = array("H",[0])*(n+1)
    for q in range(2,isqrt(n)+1):
        if not a[q]:
            for m in range(q*q,n+1,q):
                if not a[m]:
                    a[m] = q
    return a

def factor(n,a):
    f = {}
    while n>1:
        p=a[n] or n
        f[p]=f.get(p,0)+1
        n//=p
    return f

def order(base,p,m,fs):
    k=p-1
    for q in fs:
        while k%q==0 and pow(base,k//q,p)==1:
            k//=q
    return k*p if m!=p and pow(base,k,m)!=1 else k

def catalogue(n):
    sp=sift(n)
    rows={}
    primes=0
    for p in range(5,n+1,2):
        if sp[p]:
            continue
        primes+=1
        m = p if p%4==3 else p*p
        fs = factor(p-1,sp)
        x = order(3,p,m,fs)
        y = 1 if p==5 else order(5,p,m,fs)
        a,b=x//gcd(x,2),y//gcd(y,18)
        top = p if a%p==0 or b%p==0 else max((q for q in fs if a%q==0 or b%q==0),default=1)
        if p>=top*top:
            assert p!=5 and a<=n and b<=n
            # Stable generator tests on every retained base-power.
            for z,k in ((9,a),(5**18,b)):
                assert pow(z,k,m)==1
                assert all(pow(z,k//q,m)!=1 for q in factor(k,sp))
            rows[p]=(m,a,b,factor(a,sp),factor(b,sp))
    return rows,primes

def groups(row):
    for j,f in enumerate(row[3:]):
        for q,e in f.items():
            yield j,q,e

def peel(rows, reverse_priority=False):
    C=set(rows)
    deletion=[]
    rounds=stale=overlap=0
    while C:
        top={}
        F=defaultdict(set)
        for p in C:
            for j,q,e in groups(rows[p]):
                F[j,q,e].add(p)
                top[j,q]=max(e,top.get((j,q),0))
        eligible=[(j,q,e) for (j,q),e in top.items() if len(F[j,q,e])<q]
        if not eligible:
            break
        rounds+=1
        for j,q,e in sorted(eligible,reverse=reverse_priority):
            initial=F[j,q,e]
            removed=C & initial
            overlap+=len(initial)-len(removed)
            if not removed:
                stale+=1
                continue
            deletion.append((j,q,e,tuple(sorted(removed))))
            C.difference_update(removed)
    return C,deletion,(rounds,stale,overlap)

def verify_trace(rows,C,trace):
    depth={}
    live=set(C)
    def put(p):
        for j,q,e in groups(rows[p]):
            depth[j,q]=max(depth.get((j,q),0),e)
    for p in C:
        put(p)
    for j,q,e,S in reversed(trace):
        assert 0<len(S)<q and not live.intersection(S)
        assert depth.get((j,q),0)<e
        assert all(rows[p][3+j].get(q,0)==e for p in S)
        for p in S:
            put(p)
        live.update(S)
    assert live==set(rows)
    counts=Counter(z for p in C for z in groups(rows[p]))
    assert all(k>=q or any(j==u and q==v and e<f for u,v,f in counts)
               for (j,q,e),k in counts.items())

def regenerate():
 rows,_=catalogue(LIMIT)
 core,trace,_=peel(rows)
 verify_trace(rows,core,trace)
 assert len(rows)==53474 and len(core)==23793 and len(trace)==404
 assert all(r[0]==p and p%4==3 for p,r in rows.items())
 with open('core.tsv','w') as f:
  for p in sorted(core):
   f.write('\t'.join(map(str,(p,*rows[p][:3])))+'\n')
 print('H, C and independently ordered reverse groups:',len(rows),len(core),len(trace))
 return rows,core,trace
if __name__=='__main__':regenerate()
