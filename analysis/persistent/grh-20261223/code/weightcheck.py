"""Here: python3 -I -B -S code/weightcheck.py .work/single_24_1_250_9_test.txt"""
from pathlib import Path
import sys
from fractions import Fraction as F
from math import ceil,gcd,prod
from heapq import heappush,heappop
from functools import lru_cache
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent))
from markscheck import parse,rate,ratio,maximum,S,T,M,Q,phi,root,fk,mask
def up(n,d):return -(-n//d)
def test(path):
    (j,u,s,t),groups,steps,meta,ref=parse(path)
    assert (j,u,s,t)==(24,1,101,1)
    mode,bucket,depth=Path(path).read_text().splitlines()[1].split()
    assert mode=='single'
    D=int(depth);bucket=int(bucket)
    L=25;A=24*L;tables={};count=ops=0
    # Use both initial success probabilities for each choice of depth.
    def act(X,m,i,h,decision):
        def both(a,b):
            x=X[m*L+a];y=X[min(m+1,M)*L+a]
            return lambda r:up(((2**(r-1)-1)*x+y),2**(r-1))+X[min(M,m+r)*L+b]
        left,right=both(i,h),both(h,i)
        if decision:
            return (left(decision) if decision>0 else right(-decision)),decision
        xs=[left(1)]+[f(r) for r in range(2,D+1) for f in (left,right)]
        k=xs.index(min(xs))
        return xs[k],1 if k==0 else (1 if k%2 else -1)*((k+1)//2+1)
    def transfer(X,p,q,b,policy):
        nonlocal ops
        mx=max(X);K=1
        while 2*(K+2)*mx>512*p**K:K+=1
        first=not policy
        Y=[]
        for m,i in product(range(24),range(L)):
            v,d=act(X,m,i,min(i+b,j),None if first else policy[len(Y)])
            Y.append(512+up(v*ceil(F(T*(q-1),q)),T))
            if first:policy.append(d)
        for k in range(2,K+1):
            l=(k+1).bit_length()-1
            a=F(2**(l+1),k+1)-1
            c=F(T*(q-1),p**(k-1)*q)
            y,z=ceil(c*a),ceil(c*(1-a))
            for m in range(24):
                f=min(M,m+l)*L;h=min(M,m+l+1)*L
                for i,r in product(range(L),range(k+1)):
                    x=min(i+r*b,j)
                    Y[m*L+i]+=up(y*X[f+x]+z*X[h+x],T)
        ops+=1
        return Y
    for beta in sorted({k[0] for k in steps}):
        W=[(S>>35)*(2*Q if m==M else min(5*2**m,8*Q)/4) for m in range(24) for i in range(25)]
        W=list(map(int,W))
        for p,q,b,num,den in reversed(groups):
            policy=[];V=transfer(W,p,q,b,policy)
            w,lam=rate(p)
            @lru_cache(None)
            def bill(m,a):
                r=w*2**m/p
                cost=0 if m==M else int(S*lam*p/2**m/4096**2)
                y=F(p,(p-1)*p**(a-1)) if p>97 else F(0)
                def f(z):return 2*z if m==M else phi(r*z)/r
                fee=f(y)
                if a==1 and p>97:fee-=ratio(s,p)*F(beta,1000)*f(F(1))
                return cost,ceil(4096*r*y),ceil(S*fee)
            G=[]
            for m,i in product(range(24),range(25)):
                c,x,y=bill(m,max(1,up(j-i,b)))
                k=len(G);d=max(0,V[k]-W[k])
                z=up(4*d,3) if p<=31 else maximum(d,c,x)
                G.append(up((y+z)*den,T))
            W=[x+y for x,y in zip(W,G)]
            for k in range(2,num+1):
                if max(G)<=1024:
                    W=[x+64 for x in W]
                    break
                G=[up(up(2*den,k)*x,T) for x in transfer(G,p,q,b,policy)]
                W=[x+y for x,y in zip(W,G)]
            for m,i in product((0,3,8,16,21,23),(0,24,12,6)):
                assert steps[beta,p,q,m,i]==W[m*25+i]
                count+=1
        tables[beta]=W
    print('transfers cells',ops,count,'PASS',flush=True)
    assert max(map(max,tables.values()))==meta[-1]
    small=[3,5,7,11,13];R=15015
    ok={}
    for row in (root/'curve.csv').read_text().splitlines()[2:]:
        _,g,*values=map(int,row.split(','))
        for c in range(1,4):
            if any(gcd(a,15)==1 and mask(a*g,c,15) for a in range(1,15)):
                x=values[(c-1)*3]
                ok[c,g]=x-x%bucket if bucket else x
    assert set(tables)==set(ok.values())|{0}
    products=[1]
    for p in small:
        for d in products.copy():
            while d*p<=1<<22:
                d*=p;products.append(d)
    sums=[0]*4;original=sums.copy()
    draws=peak=visits=cover=0
    for d in sorted(products):
        fac=fk.factorize(d)
        r=sorted(prod(s) for s in product(*([p**v for v in range(k+1)] for p,k in fac.items())))
        ds=[(min(24,(a-1).bit_length()),gcd(R,a)) for a in r]
        peak=max(peak,len(ds));visits+=len(ds)
        X=2**128*prod(4*(p-1) if d%p==0 else 3*p-4 for p in small)
        Y=R*243*d
        cover+=len(ds)*X//Y
        for c in (1,2,3):
            a=[(i,tables[ok[c,g]]) for i,g in ds if (c,g) in ok]
            if not a:continue
            n=len(a);m=n.bit_length()-1
            base=sum((2**(m+1)-n)*v[m*L+i]+(2*n-2**(m+1))*v[(m+1)*L+i] for i,v in a)
            original[c]+=up(base*X,n*S*Y)
            h=[];total=0
            def put(k,m):
                i,v=a[k]
                gain=max(0,v[m*L+i]-v[(m-1)*L+i])
                heappush(h,(-gain*2**m,k,m))
            for k,(i,v) in enumerate(a):put(k,M);total+=v[M*L+i]
            left=2**M-n
            while left and h:
                key,k,m=heappop(h)
                if not key:break
                z=min(left,2**(M-m))
                left-=z;total-=(-key*z)//2**M
                draws+=1
                if m>1:put(k,m-1)
            sums[c]+=up(min(total,up(base,n))*X,S*Y)
    assert (len(products),visits,peak,cover)==meta[:4]
    for c in (1,2,3):assert (sums[c],original[c])==(ref[c][0],ref[c][2])
    print('products visits selections',len(products),visits,draws,'PASS')
if __name__=='__main__':test(sys.argv[1])
