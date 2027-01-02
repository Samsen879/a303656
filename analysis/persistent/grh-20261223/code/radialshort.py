"""Here after bash code/radialrows.sh 1024 1025 3 1:
python3 -I -B -S code/radialshort.py check | cmp - code/receipts/radialshort_check.txt
python3 -I -B -S code/radialshort.py real | cmp - code/receipts/radialshort_real.txt"""
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations,product
from fractions import Fraction as F
from pathlib import Path
from math import gcd,prod,ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radial import fac,ds,psi,both,invI,fk,active
from radialrows import read,local
from rays import price
def neg(l,k):
    if k>=2:return F()
    return F(1,3*l-4) if l<=31 else F(1,l)
@cache
def plan(e,T):
    P=fac(e);p=1;A=F(1);done=False
    for l in sorted(P,reverse=True):
        for i in range(1,P[l]+1):
            p*=l
            A*=F(l+1,1+l*neg(l,P[l])) if i==1 else l
            if A>=T:done=True;break
        if done:break
    assert p<=max(max(P),4*T*T) and e%p==0
    assert A>=T or p==e
    r=max((neg(l,k) for l,k in P.items() if p%l),default=F())
    return p,r,A
def unm(e,v,c):
    return prod((-neg(l,fac(e)[l]) for l,k in fac(v).items() if c%(l**k)),start=F(1))
def plus(x,r):
    return (1-r)*x/2+(1+r)*abs(x)/2
@cache
def sharp(e,c,T):
    v,r,A=plan(e,T)
    a=unm(e,e,c)
    if e==v:return F(),F()
    b=unm(e,v,c)
    z=plus(b,r)
    assert a<=z<=abs(b)<=1
    return price(e)*(z-a),price(e)*(abs(b)-a)
def check():
    n=x=w=miss=atom=0
    for e in range(3,4096,2):
        P=fac(e);j=price(e);b=both(e)[0]
        for c in ds(e):
            k=prod((both(l**a)[0]+both(l**a)[1]*(int(c%(l**a)==0)-F(1,psi(l**a)))
                    for l,a in P.items()),start=F(1))
            assert k==j*unm(e,e,c)
            atom+=1
        for T in (2,4,8,16,64,256,8192):
            v,r,A=plan(e,T);n+=1
            if v==e:continue
            miss+=1;rows=fac(v)
            vals=[(psi(l**k),neg(l,P[l])) for l,k in rows.items()]
            for bits in product((0,1),repeat=len(vals)):
                # 1 means a nonconstant local component.
                u=prod((1+t if s else 1-(m-1)*t) for (m,t),s in zip(vals,bits))
                y=prod((1-t if s else 1+(m-1)*t) for (m,t),s in zip(vals,bits))
                assert u>=0 and y>=0
                if not any(bits):
                    c=((1-r)*u+(1+r)*y)/(2*psi(v))
                    assert F(b,j)<=c<=F(1,A)<=F(1,T)
                x+=1
            for c in ds(e):
                z,z0=sharp(e,c,T)
                w+=int(z<z0)
    print("local products, plans, shortened, Fourier components, strictly sharper",atom,n,miss,x,w,"PASS")
    for T in (4,16,64):
        for e in range(3,170,2):
            v,r,A=plan(e,T)
            if v==e:continue
            u=sum(plus(unm(e,v,c),r)*prod((psi(l**k)-1 if c%(l**k) else 1) for l,k in fac(v).items())
                  for c in ds(v) if gcd(c,v//c)==1)/psi(v)
            assert F(both(e)[0],price(e))<=u<=1/A
    print("row means by matching subsets PASS")
def lift(p,h,g,q,l,m):
    # Determine the l-primary depth directly from M, checking the final binary powers against D.
    M,D,r=local(p,h,g,q)
    z=1
    while M%(z*l)==0:
        if pow(9,M//(z*l),p)!=1 or pow(25,M//(z*l),p)!=1:break
        z*=l
    assert (M//D)%z==0 and (M//D)%(z*l)!=0 and r%m==0
    a,b=pow(9,M//(z*m),p),pow(25,M//(z*m),p)
    A,B=pow(9,D//m,p),pow(25,D//m,p)
    assert pow(A,M//(D*z),p)==a and pow(B,M//(D*z),p)==b
    switch=pow(a,m//l,p)==1
    base,target=(b,a) if switch else (a,b)
    assert pow(base,m//l,p)!=1
    t=1
    for i in range(m):
        if t==target:break
        t=t*base%p
    else:raise ValueError("direction")
    x,y=(1,i) if switch else (i,1)
    assert pow(A,x,p)==pow(B,y,p)
    return x,y,z
TESTS=(2,4,8,16,32,64,128,256,512,2048,8192)
@cache
def extra(m,c):
    if c==m:return [(0,0)]*len(TESTS)
    out=[]
    for T in TESTS:
        pos=absval=F()
        for e in ds(m)[1:]:
            a,b=sharp(e,gcd(e,c),T)
            pos+=a;absval+=b
        out.append((pos,absval))
    return out
def real():
    head,rows,qs,cost=read('.work/radialrows_1024_1025_3_1.csv')
    assert head==[1024,1025,3]
    selected=(101,127,211,241)
    count=Counter();lo=Counter();hi=Counter();den=1<<150
    for q in selected:
        rr=rows[q];count['labels']+=len(rr)
        ms={p:local(p,h,g,q)for p,h,g,s in rr};R={}
        hits=Counter(l**k for M,D,r in ms.values() for l,v in fac(r).items()for k in range(1,v+1))
        for p,h,g,s in rr:
            M,D,r=ms[p];count['C>1']+=D!=M
            for l,k in fac(r).items():
                m=max([1]+[l**a for a in range(1,k+1) if hits[l**a]>=2])
                if m==1:continue
                x,y,z=lift(p,h,g,q,l,m)
                R[p,l]=x,y
                count['local tests']+=1;count['strip']+=z>1
        for (p,_,_,s),(t,_,_,f) in combinations(rr,2):
            M,D,r=ms[p];N,E,u=ms[t]
            count['pairs']+=1
            if r==1 or u==1:continue
            m=gcd(r,u)
            if m==1:continue
            c=1
            for l,k in fac(m).items():
                a,b=R[p,l];x,y=R[t,l]
                c*=gcd(a*y-b*x,l**k)
            if c==m:continue
            count['nonmatch']+=1
            z=F(2*den,M*N*invI(r)*invI(u))
            par=[i for i in (1,2,3) if active(i,M) and active(i,N)]
            for T,(a,b) in zip(TESTS,extra(m,c)):
                if not b:continue
                for h,w in enumerate((a,b)):
                    if w:
                        v=w*z;l=int(v);k=ceil(v)
                        for j in par:lo[j,T,h]+=l;hi[j,T,h]+=k
    print('q',*selected,sorted(count.items()))
    print('additional ordered price x1e21: T, 01 10 11 each sharp and absolute, outward floor ceil')
    for T in TESTS:
        out=[]
        for j in (1,2,3):
            for h in (0,1):
                out+=[lo[j,T,h]*10**21//den,ceil(F(hi[j,T,h]*10**21,den))]
        print(T,*out)
    assert count['strip']>0
    print('directed comparison PASS')
if __name__=='__main__':{'check':check,'real':real}[sys.argv[1]]()
