"""Here: python3 -I -B -S code/hgverify.py 17 0 1 362 | cmp - code/receipts/hgsmall.txt"""
import sys,csv
from pathlib import Path
from math import gcd,prod,ceil,isqrt
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordscale import fk,R
@cache
def primitive(a,n,s):
    # Divide by the exact components of all smaller orders, independent of Mobius.
    assert n%2 and s in (-1,1)
    d=[]
    for i in range(1,isqrt(n)+1,2):
        if n%i==0:
            if i!=n:d.append(i)
            if i>1 and i*i!=n:d.append(n//i)
    q,r=divmod(a**n-s,prod(primitive(a,k,s) for k in d))
    assert r==0 and q>0
    return q
def coverage(k):
    assert k<=17
    # Same interface as fibrekit. A complete independent list up to the cut.
    out=set()
    for p in fk.inert_primes(7,1<<k):
        h,g=fk.periods(p)
        if h*g<1<<k:
            u,x=(h,3) if h<=g else (g,5)
            y=pow(x,u,p)
            s=1 if y==1 else -1
            assert (y-s)%p==0
            out.add((u,x,s,p))
    return out
def short(k):
    full={}
    limit=(1<<k)-1
    # Direct consecutive odd powers. Include all low orders, no elision by multiples.
    for u in range(1,isqrt(limit)+1,2):
        for x in [3,5]:
            b=25 if x==3 else 9
            for s in [1,-1]:
                if u%x==0 and s==(1 if x==3 else -1):continue
                m=primitive(x,u,s)
                if m<=1:continue
                y=pow(b,u,m)
                r=1
                for v in range(u,limit//u+1,2):
                    if v>u or x==3:
                        r=r*(y-1)%m
                    y=y*b*b%m
                w=gcd(r,m)
                if w>1:full[u,x,s]=w
    return full
def small_divide(n,level,u):
    # Only need to show that no prime above level divides the gcd.
    # A proper primitive factor of interest is 1 mod 2u.
    orig=n;used=[]
    i=1
    while n>level and i<=100000:
        d=2*u*i+1
        if d>level:break
        while n%d==0:
            n//=d;used.append(d)
        i+=1
    if n>level:
        for q in fk.primes_upto(1000000):
            while n%q==0:n//=q;used.append(q)
            if n<=level:break
    assert prod(used)*n==orig and all(1<q<=level for q in used)
    return n,used
def table(k,J,first,last):
    B=1<<k
    with (R/f'hgfloor_{k}_{first}_{last}_{J}.csv').open() as f:
        data=csv.reader(f)
        assert next(data)==['range',str(k),str(first),str(last),str(J)]
        hits={}
        for z in data:
            if z[0]=='totals':
                totals=tuple(map(int,z[1:]))
                break
            assert z[0]=='hit'
            u,x,s,r=map(int,z[1:])
            assert first<=u<last and u%2==1 and x in (3,5) and s in (-1,1)
            assert (u,x,s) not in hits and r>1
            hits[u,x,s]=r
        assert next(data,None) is None
    rows=steps=used=0
    for u in range(first,last,2):
        if u*u>=B:break
        for x in (5,3):
            v=(B-1)//u
            if not v%2:v-=1
            if v<u+(2 if x==5 else 0):continue
            for s in (1,-1):
                if u%x==0 and (x==3)==(s==1):continue
                rows+=1
                m=primitive(x,u,s)
                r=hits.get((u,x,s),1)
                assert m%r==0
                if m<=1<<J:
                    assert r==1
                    continue
                used+=1
                steps+=(v+1)//2-max((v//3+1)//2,(u-1)//2+(x==5))
    above={a:w for a,w in hits.items() if w>1<<J}
    assert (rows,used,steps,max((t.bit_length() for t in hits.values()),default=int(used>0)),len(above))==totals
    print('range',first,last,'rows scans steps bits above',*totals,'hits',len(hits))
    return hits,above
def main(k,J,L):
    assert L[0]==1 and all(a<b and a%2==1 for a,b in zip(L,L[1:]))
    hits={};over={}
    for a,b in zip(L,L[1:]):
        tab,huge=table(k,J,a,b)
        hits.update(tab);over.update(huge)
    if J==0:
        assert k<=17 and (L[-1]|1)>isqrt((1<<k)-1)
        rows=short(k)
        # Need identical support, not identical powers in a product.
        assert set(rows)==set(hits)
        for key,t in rows.items():
            m=hits[key]
            assert t%m==0 and pow(m,t.bit_length(),t)==0
        found=coverage(k)
        assert all(hits[u,x,s]%p==0 for u,x,s,p in found)
        print('support',len(rows),'all inert up to',1<<k,'inside',len(found))
    else:
        assert J>=39 and k==27
        top=0;cnt=0
        for (u,x,s),t in sorted(over.items()):
            n,factors=small_divide(t,1<<J,u)
            assert n<=1<<J,(u,x,s,t,n)
            top=max(top,n,*factors);cnt+=len(factors)
        print('hits',len(hits),'over',len(over),'removed',cnt,'max-piece',top,
              'complete',int((L[-1]|1)>isqrt((1<<k)-1)))
if __name__=='__main__':
    main(int(sys.argv[1]),int(sys.argv[2]),list(map(int,sys.argv[3:])))
