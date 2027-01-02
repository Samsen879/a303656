"""After bash code/radialrows.sh 1024 1025 3 1, here:
python3 -I -B -S code/radiallevels.py | cmp - code/receipts/radiallevels.txt
python3 -I -B -S code/radiallevels.py true | cmp - code/receipts/radiallevels_true.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache,lru_cache
from itertools import combinations_with_replacement
from math import prod,gcd,ceil
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialdegree import fk,fac,psi,ds,price,both,invI,pivot,length_pair,low,active,split
from radialrows import read,local
from radialshort import lift
T=8192;DEN=2**168
@cache
def loc(l,k,z,c):
    Z=Y=F(1)
    for h in range(1,k+1):
        w=l**h
        _,_,R,H=length_pair(w,z,c)
        assert H*price(w)==both(w)[0]
        Z+=price(w)*R;Y+=both(w)[0]
    return Z,Y
@cache
def full(m,z,c):
    Z=Y=F(1)
    for l,k in fac(m).items():
        h=l**k
        a,b=loc(l,k,gcd(z,h),gcd(c,h))
        Z*=a;Y*=b
    return Z,Y
@cache
def rate(l,a,b):
    m,c,d=split(l,a,b)
    return (m/(m+c)).as_integer_ratio()
@lru_cache(4096)
def poly(l,x,y):
    v=[1];d=1
    for t in fk.primes_upto(l-1)[1:]:
        a,b=rate(t,fac(x).get(t,0),fac(y).get(t,0))
        v=[p*a+r*(b-a) for p,r in zip(v+[0],[0]+v)]
        d*=b
    assert sum(v)==d
    return v,d
@cache
def blocks(m):
    out=[]
    if m<T:return out
    for w in ds(m)[1:]:
        v=pivot(w,T)
        if not v:continue
        l=min(fac(v))
        if min(fac(w))==l:out.append((w,v,l,low(l,m)))
    return out
def sample(q,rows,stats,true):
    ms={};R={}
    for p,h,g,s in rows:
        M,D,r=local(p,h,g,q);u=M
        while u%q==0:u//=q
        assert u%r==0
        ms[p]=M,r,u
        stats['labels']+=1;stats['lifts']+=int(r!=u)
    hits=Counter(l**h for M,r,u in ms.values() for l,b in fac(r).items() for h in range(1,b+1))
    for p,h,g,s in rows:
        for l,b in fac(ms[p][1]).items():
            m=max([1]+[l**a for a in range(1,b+1) if hits[l**a]>=2])
            if m==1:continue
            x,y,_=lift(p,h,g,q,l,m);R[p,l]=x,y
            stats['local']+=1
    for p,t in combinations_with_replacement(ms,2):
        M,r,u=ms[p];N,i,j=ms[t]
        par=[s for s in [1,2,3] if active(s,M) and active(s,N)]
        if not par:continue
        z=gcd(r,i);m=gcd(u,j);c=z
        if p!=t:
            for l,b in fac(z).items():
                x,y=R[p,l];a,d=R[t,l]
                c=c//l**b*gcd(x*d-a*y,l**b)
        assert m%z==0 and z%c==0
        stats['pairs']+=1
        if true:u,j,m=r,i,z
        W=F((1+(p!=t))*DEN,M*N*invI(u)*invI(j))
        yield p==t,par,u,j,m,z,c,W
Z=defaultdict(Counter);count=defaultdict(Counter)
def push(diag,par,col,num,den):
    h=num//den
    for s in par:
        Z[s,int(diag)][col]+=h;count[s,int(diag)][col]+=1
def run(true=False):
    if true:print('using true r throughout')
    head,rows,_,_=read('.work/radialrows_1024_1025_3_1.csv')
    assert head==[1024,1025,3]
    selected=(101,127,211,241)
    stats=Counter()
    for q in selected:
        for diag,par,u,j,m,z,c,W in sample(q,rows[q],stats,true):
            a,b=full(m,z,c)
            if true:
                assert a==c*invI(z)*prod((1+F(2,l)for l in fac(z) if l>31 and c%l),start=F(1))
            total=a-b
            small=total;large=shift=extra=F()
            for w,v,l,h in blocks(m):
                stats['blocks']+=1
                x,y=low(l,u),low(l,j)
                assert gcd(x,y)==h
                f,g=full(h,gcd(h,z),gcd(h,c))
                r,b0,P,H=length_pair(w,gcd(w,z),gcd(w,c))
                R,U,_,_=length_pair(v,gcd(v,z),gcd(v,c))
                assert H*price(w)==both(w)[0]
                K=h*invI(h)
                small-=price(w)*(P*f-H*g)
                large+=price(w)*K*(R-U)
                shift+=price(w)*(K*U-H*g)
                extra+=price(w)*(K*R-P*f)
                if R==U:continue
                p,d=poly(l,x,y)
                B=W*price(w)*K*(R-U)
                for k,n in enumerate(p):
                    push(diag,par,k,B.numerator*n,B.denominator*d)
            if true and diag:assert extra==0
            assert shift>=0 and extra>=0 and total+extra==small+large+shift
            for col,val in enumerate((m*invI(m),total,small,large,shift,extra),1):
                h=W*val
                push(diag,par,-col,h.numerator,h.denominator)
        print("through q",q,sorted(stats.items()),flush=True)
    print('T',T,'x1e27 floor and ceiling. negative depths -1 through -6: U, exact excess, small, grouped, mean shift, additional. Sum diag+off.')
    for s in [1,2,3]:
        def bounds(k,parts=(0,1)):
            a=sum(Z[s,h][k] for h in parts);b=a+sum(count[s,h][k] for h in parts)
            return a,b
        def out(k,parts=(0,1)):
            a,b=bounds(k,parts)
            return [a*10**27//DEN,-(-b*10**27//DEN)]
        n=max(set(Z[s,0])|set(Z[s,1]))
        for k in range(-6,n+1):
            assert bounds(k)[1]>=0
            print(s,k,*out(k),*out(k,(1,)),*out(k,(0,)))
        for h in (0,1):
            a,b=bounds(-4,(h,))
            assert sum(bounds(k,(h,))[0]for k in range(n+1))<=b
            assert sum(bounds(k,(h,))[1]for k in range(n+1))>=a
        for j in [1,2,4,6,8,10,12,16]:
            a,b=map(sum,zip(*(bounds(k) for k in range(j,n+1))))
            print(s,'tail',j,a*10**27//DEN,-(-b*10**27//DEN))
    print("independent lift, original, prefix and levels PASS")
if __name__=='__main__':
    assert sys.argv[1:] in ([],['true'])
    run(bool(sys.argv[1:]))
