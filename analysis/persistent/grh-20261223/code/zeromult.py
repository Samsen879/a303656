"""Here: python3 -I -B -S code/zeromult.py"""
from math import gcd,prod
from itertools import product
from collections import Counter
def phi(p,a):
    return (p-1)*p**(a-1) if a else 1
def ram(p,a,x):
    return p**a*(x%p**a==0)-p**(a-1)*(x%p**(a-1)==0)
def series(q,k,m):
    # q^k and the preceding geometric sum modulo m
    a=b=1;y=0
    while k:
        if k&1:y=(y+a*b)%m;a=a*q%m
        b=b*(q+1)%m;q=q*q%m;k//=2
    return a,y
def action(p,a,b):
    n=p**a;M=p**b
    units=[x for x in range(M) if x%p]
    fixed=Counter()
    base=Counter()
    for w in units:
        for x in range(n):
            base[x,w]=phi(p,b)*ram(p,a,x) if w==1 else 0
    for j in range(b-a+1):
        V={v:0 for v in units} if j==0 else {}
        if j:
            r=pow(1+p,p**(j-1),M);v=1;h=0
            for y in range(p**(b-j)):
                assert v not in V and (v,h)==series(r,y,M)[:1]+(series(r,y,n)[1],)
                V[v]=h;h=(h+v)%n;v=v*r%M
            assert (v,h)==(1,0)
        rep=[1] if j==0 else [x for x in range(p**j) if x%p]
        assert len(rep)*len(V)==len(units)
        assert len({x*v%M for x in rep for v in V})==len(units)
        for m,sign in ((n,1),(n//p,-1)):
            for v,y in V.items():
                for r in rep:
                    for u in range(m):
                        # (x,v)(u,r)=(u,r)(y,v) mod translations by m
                        for x in range((u+r*y-v*u)%m,n,m):
                            fixed[x,v]+=sign
    for key,ans in base.items():assert phi(p,a)*fixed[key]==ans
    return len(base)
def main():
    count=sum(action(p,a,b) for p,m in ((3,6),(5,4),(7,3),(11,2),(13,2))
              for b in range(1,m+1) for a in range(1,b+1))
    print('local group elements',count)
    n=0
    for p in (3,5,7,11,13,17,23,31,97):
        for b in range(1,19):
            for a in range(1,b+1):
                for k in range(a,b+1):
                    z=1
                    for j in range(1,b-a+1):
                        e=max(j,a)
                        if k<e:continue
                        r=pow(1+p,p**(j-1),p**b)
                        v,u=series(r,p**(k-j),p**b)
                        if k<b:assert (v-1)%p**k==0 and (v-1)%p**(k+1)!=0
                        else:assert v==1
                        assert u%p**(k-j)==0 and u%p**(k-j+1)!=0
                        y=phi(p,j)*ram(p,a,u)
                        assert y%phi(p,a)==0
                        z+=y//phi(p,a)
                    assert z==p**(b-a)*(k==b)
                    n+=1
    print('valuation rows',n)
    best=[]
    for p in (3,5,7,11,13):
        r=4 if p==3 else 2
        for a in range(6):
            assert (a+1)**4<=r*r*p**a
            if a>=3:assert (a+2)**4<p*(a+1)**4
        best.append(r)
    assert prod(best)==64 and 384*9*64*2**30<2**48
    assert 7500*2**30<2**48
    print('tau and support multipliers PASS')
if __name__=='__main__':main()
