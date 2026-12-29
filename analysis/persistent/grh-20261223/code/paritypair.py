"""Here: python3 -I -B -S code/paritypair.py | cmp - code/receipts/paritypair.txt"""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import gcd,prod,isqrt,ceil
from pathlib import Path
from bisect import bisect_left
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'wave4'/'tools'))
import fibrekit as fk
early=(5,7,11)
late=(13,17,19,23,29,31,37,41)
AC={5:((1,),(2,)),7:((1,),(2,)),11:((1,),tuple(range(3,11)))}

def constants():
    # We only use s>=2^30 here; the theorem also requires the FULLFACTOR scales.
    s=2**30
    assert 3**2>2**3 and 3**5<2**8
    assert 20000*F(3,2)>2*4000+10000
    assert 500>400+10 and 1500>1000+200
    assert 1610+100-4000+10<-1100
    assert F(81,1000)*2**16>1
    assert 500*s<s*s
    assert 9*2**10<2**(10000-8001)
    assert 4*F(1,37)<1 and F(8,15)*F(99,100)>F(1,2)
    print('constants PASS')

def crt(rs,vs):
    Q=prod(rs)
    return sum(x*(Q//r)*pow(Q//r,-1,r) for x,r in zip(vs,rs,strict=True))%Q

def table(q):
    if q in early:
        return 3*q,[(v,v) for x in AC[q][0] for v in (crt((3,q),(1,x)),)]
    a=25 if q==13 else 5
    D=3*a*7*11*q;T=[]
    for i,z,c,h in product((1,2),range(a//5),AC[11][1],range(1,q)):
        x=crt((3,a,7,11,q),(1,i+5*z,i,c,h))
        Y=crt((3,a,7,11,q),(1,3-i+5*z,i,c,h))
        assert (x-Y)%(3*7*11*q)==0 and x%5!=Y%5
        T.append((x,Y))
    assert len({w for pair in T for w in pair})==2*len(T)
    for b in (D//a,D//7):
        assert Counter(x%b for x,y in T)==Counter(y%b for x,y in T)
    return D,T

def prime_cert(p,factors):
    # Prime divisors of p-1 are from the ordinary sieve and the given small D.
    for r in factors:
        assert any(pow(b,p-1,p)==1 and gcd(pow(b,(p-1)//r,p)-1,p)==1
                   for b in range(2,250))

def labels():
    used=set();prices=F()
    ps=fk.primes_upto((1<<37)//(3*5*7*11*17)+1)
    print('q D labels first-l last-l')
    for q in early+late:
        D,T=table(q)
        X=1<<(16 if q in early else 37)
        first=None;index=0
        for l in ps[bisect_left(ps,max(X//(2*D)+1,isqrt(X)+1)):]:
            if l in used:continue
            p=2*D*l+1
            if p>2*X:break
            if not fk.is_prime(p):continue
            M=D*l
            if pow(3,2*M//3,p)!=pow(5,2*M//3,p):continue
            if fk.periods(p)!=(M,M):continue
            if first is None:first=l
            ds=tuple(fk.factorize(D))
            prime_cert(p,(2,l,*ds))
            assert p%12==7 and X<p<=2*X and l*l>X and l>D
            assert all(pow(x,M//r,p)!=1 for r in (l,*ds) for x in (9,25))
            e=l*pow(l,-1,2*D)
            a=pow(3,e,p)
            assert pow(a,M,p)==p-1 and fk.order(a*a%p,p)==D
            for t in T[index]:
                assert t%3==1 and gcd(t,D)==1
                b=pow(a,t,p)
                if pow(b,M,p)!=pow(5,M,p):b=p-b
                assert pow(b,M,p)==pow(5,M,p)
                assert pow(b,2*M//3,p)==pow(5,2*M//3,p)
                assert fk.order(b*b%p,p)==D and pow(a,2*t,p)==pow(b,2,p)
                assert pow(a,1+2*((2*t-1)*pow(2,-1,D)%D),p)==p-pow(b,2,p)
            index+=1;used.add(l);prices+=F(1,l*l)
            if index==len(T):break
        assert index==len(T),(q,index,len(T))
        print(q,D,index,first,l,flush=True)
    print('positions and true upper x1e15',len(used),ceil(10**15*prices))

def delta(q):
    return F(1,4) if q<=31 else F(1,2)

def factor(q):
    d=delta(q)
    return 1/(4*d*(1-d))

def swap(x,y,p,n):
    a,b,m=x,y,n
    while m>1 and a%p==0 and b%p==0:
        a//=p;b//=p;m//=p
    if m==1 or (a*b)%p==0:return x,y
    r=a*pow(b,-1,p)%p
    return (x+({1:2,2:1}.get(r,r)-r)*y)%n,y

def masks(q,x,y):
    # A,C signs possible in this coordinate for each of its two precisions.
    def calc(n):
        return tuple(any((x-t*y)%n==0 for a in S for t in range(a,n,q)) for S in AC[q])
    a=calc(q)
    return a,calc(25) if q==5 else a

@cache
def local(q,active):
    n=25 if q==5 else q
    c=Counter()
    for x,y in product(range(n),repeat=2):
        a=masks(q,x,y)
        if q<11:
            u,v=swap(x,y,q,n)
            assert swap(u,v,q,n)==(x,y)
            assert masks(q,u,v)==tuple((j,i) for i,j in a)
        c[a]+=1
    alpha=F(sum(v for m,v in c.items() if active and m[0][0]),n*n)
    assert alpha<=delta(q)
    dist={m:F(v,n*n)/(1-alpha) for m,v in c.items() if not(active and m[0][0])}
    assert sum(dist.values())==1
    return alpha,dist

def event(T,high,sgn):
    a,b,c=[row[high] for row in T]
    return c[1] and any(a[j] and b[j^sgn] for j in (0,1))

def history(I):
    # Base A=B' mod 3 activates all possible hits. Every other base has zero price.
    a=[local(q,I>>i&1) for i,q in enumerate(early)]
    base=sum(factor(q)*h*h for q,(h,w) in zip(early,a))/3
    cost={}
    for sgn in (0,1):
        outcomes=Counter()
        for v in product(*(list(w.items()) for h,w in a)):
            m,p=zip(*v)
            outcomes[tuple(event(m,i,sgn) for i in (0,1))]+=prod(p)
        assert sum(outcomes.values())==1
        z=[]
        for q in late:
            hits=sum(any((x-t*y)%q==0 for t in range(1,q)) for x,y in product(range(q),repeat=2))
            assert hits==1+(q-1)**2
            z.append(sum(v for m,v in outcomes.items() if m[q==13])*factor(q)*F(hits,q*q)**2/3)
        cost[sgn]=outcomes,z
    if I&3!=3:
        assert cost[0]==cost[1]
    elif I==7:
        assert all(t==0 for t in cost[1][1])
        out=base+sum(cost[0][1])
        assert base<F(1,25)<out,(base,out)
        print('price x1e12 up, +, -',ceil(out*10**12),ceil(base*10**12))
        print('conditional active',sorted(cost[0][0].items()))
    return I&3!=3

def check():
    assert sum(history(i) for i in range(8))*2**len(late)==1536
    print('same history law, omitted early 1 or 2, whole-group subsets',1536)

if __name__=='__main__':
    constants();check();labels();print('PASS')
