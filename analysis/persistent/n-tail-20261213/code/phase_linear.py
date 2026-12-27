# python3 -I -B code/phase_linear.py
"""Build the two CRT corrections, then independently test the full jet lattice."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from phase_conductor import Bexp,hexp,powpart,vertical,local,Poly,X,U
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
from collections import Counter
from math import prod,gcd,comb
from functools import cache
C=Counter()
I={(0,0):1};PU={(1,0):1,(0,0):-1};PV={(0,1):1,(0,0):-1}
def bez(a,b):
    if not b:return abs(a),1 if a>0 else -1,0
    g,x,y=bez(b,a%b)
    return g,y,x-(a//b)*y
def compact(w,m=0):
    if m:return {k:v%m for k,v in w.items() if v%m}
    return {k:v for k,v in w.items() if v}
def scale(a,c):return compact({k:y*c for k,y in a.items()})
def add(*w):
    a=Counter()
    for v in w:a.update(v)
    return compact(a)
def mul(a,b,m=0):
    z=Counter()
    for (i,j),x in a.items():
        for (r,s),y in b.items():z[i+r,j+s]+=x*y
    return compact(z,m)
def power(a,n,m=0):
    v=I
    for _ in range(n):v=mul(v,a,m)
    return v
def jet(v,u):
    return { (r,s):sum(z*comb(i,r)*comb(j,s) for (i,j),z in v.items())
            for r in range(u) for s in range(u-r)}
def subtractjet(v,u):
    a=v
    for (i,j),x in jet(v,u).items():a=add(a,scale(mul(power(PU,i),power(PV,j)),-x))
    return a
def bivariate(w,x,y):
    v=Counter()
    for (i,j),a in w.items():v[i]+=a*y**j
    z=0
    for i in range(max(v,default=-1),-1,-1):z=z*x+v[i]
    return z
def groups(w,r):
    b={}
    for k,x in w.items():b.setdefault(k[1-r],{})[k[r]]=x
    return b.items()
def key(i,j,r):return (j,i) if r else (i,j)
def syndiv(w,axis):
    q={};r={}
    for j,v in groups(w,axis):
        a=0
        for i in range(max(v),0,-1):
            a+=v.get(i,0)
            if a:q[key(i-1,j,axis)]=a
        a+=v.get(0,0)
        if a:r[key(0,j,axis)]=a
    return q,r
def split(w,u):
    z=[]
    for i in range(u):
        w,r=syndiv(w,0)
        for _ in range(u-i):
            r,v=syndiv(r,1);assert not v
        z.append(r)
    return z+[w]
@cache
def axis(d,p,r):
    H=local(p,powpart(d,p))
    t=[(1-X)**d,(1+X)**d][r]
    f=Poly(Poly(H.as_expr(),X,domain='ZZ[U]').resultant(Poly(U-t,X,domain='ZZ[U]')),U)
    assert f.LC()==1
    return tuple(map(int,f.all_coeffs()[::-1]))
def reduce(w,d,p,m):
    w=compact(w,m)
    for r in range(2):
        f=axis(d,p,r);h=len(f)-1
        result={}
        for j,t in groups(w,r):
            for n in range(max(t),h-1,-1):
                v=t.pop(n,0)%m
                if v:
                    for i,c in enumerate(f[:-1]):t[n+i-h]=(t.get(n+i-h,0)-c*v)%m
            result.update({key(i,j,r):v for i,v in t.items() if v})
        w=result
    return compact(w,m)
def theta_sub(a,d,M):
    # Explicit evaluation at U=(1-X)^d,V=(1+X)^d modulo X^M.
    z=[0]*M
    for j,w in groups(a,0):
        L=[0]*M
        for i,x in w.items():
            for r in range(M):L[r]+=x*comb(d*i,r)
        for r,x in enumerate(L):
            for t in range(M-r):z[r+t]+=(-1)**r*x*comb(d*j,t)
    return z
def direct(a,d,u,T):
    v=theta_sub(a,d,T)
    # Read C/(4-X), independently of either CRT construction.
    for i in range(T):
        if i:v[i]+=v[i-1]
        assert v[i]%4==0
        v[i]//=4
    assert not any(v[:u])
    vu=theta_sub(PU,d,T);vv=theta_sub(PV,d,T)
    def multiply(x,y):
        return [sum(x[k]*y[n-k] for k in range(n+1)) for n in range(T)]
    col=[]
    z=[1]+[0]*(T-1)
    for i in range(T):
        w=z
        for j in range(T-i):
            if i+j>=u:col.append(w[u:])
            w=multiply(w,vv)
        z=multiply(z,vu)
    H=hermite_normal_form(Matrix(col).T, D=d**sum(range(u,T)))
    x=H.inv()*Matrix(v[u:])
    return all(t.q==1 for t in x)
def check(d,u,T):
    a,b=(-3)**d,5**d
    g,r,s=bez(a-1,b-1);G=g//(g&-g)
    assert g==4*G
    y=add(scale(PU,r),scale(PV,s));w=add(scale(I,g),scale(y,-1))
    y0=power(y,u);n=4**T*G**u
    # Use both a single primitive jet and an asymptotic two-term base.
    L=int(T**.5)
    L0=power({(L,0):1,(0,0):-1},u)
    k=n//(a**L-1)**u
    base=add(scale(L0,k),scale(y0,(n-k*(a**L-1)**u)//g**u))
    assert bivariate(base,a,b)==n
    primes=[p for p in (3,5) if d%p==0]
    W=prod(p**Bexp(d,p) for p in primes)
    H=prod(p**(hexp(d,p)+(T-1)//(p-1)) for p in primes)
    E={};z=scale(base,-1)
    for p in primes:
        q=p**Bexp(d,p);s=d//powpart(d,p);L=64*s*s;R=powpart(d,p)*L
        r=int(p==5)
        ch={(j*(1-r),j*r):v for j,v in enumerate(axis(d,p,r))}
        N=(T+R-1)//R+Bexp(d,p)-1
        # High-degree correction uses a small integral representative of Q_p.
        v=vertical(d,p)
        K=power(v,N+u)
        x=mul(ch,K)
        assert not any(jet(x,u).values())
        c=n*pow(bivariate(x,a,b),-1,q)%q
        E[p]=scale(x,c)
        z=add(z,scale(E[p],(W//q)*pow(W//q,-1,q)))
    z=subtractjet(compact(z,W),u);m=bivariate(z,a,b)
    assert m%(g**u*W)==0
    z=add(z,scale(y0,-m//g**u))
    c=add(base,z)
    assert bivariate(c,a,b)==n and not any(jet(c,u).values())
    if direct(c,d,u,T):C['before']+=1
    delta=[{} for _ in range(u+1)]
    for p in primes:
        q=p**Bexp(d,p);m=hexp(d,p)+(T-1)//(p-1);N=p**m
        D=add(c,scale(E[p],-1))
        assert all(z%q==0 for z in D.values())
        D={k:v//q for k,v in D.items()}
        # Inverse of w=g-y in the tensor of the two characteristic quotients.
        h=len(axis(d,p,0))-1
        inv=I
        for _ in range(2*h*m):
            inv=reduce(add(I,mul(inv,scale(y,pow(g,-1,N)),N)),d,p,N)
        inv=compact(scale(inv,pow(g,-1,N)),N)
        assert reduce(add(mul(w,inv),scale(I,-1)),d,p,N)=={}
        for j,v in enumerate(split(D,u)):
            uu=reduce(v,d,p,N)
            res=reduce(mul(uu,inv,N),d,p,N)
            assert not reduce(add(mul(w,res),scale(uu,-1)),d,p,N)
            delta[j]=add(delta[j],scale(res,(H//N)*pow(H//N*W//q,-1,N)))
    out=c
    for j,part in enumerate(delta):
        corr=mul(w,compact(part,H))
        out=add(out,scale(mul(mul(power(PU,j),power(PV,u-j)),corr),-W))
    assert not any(jet(out,u).values()) and bivariate(out,a,b)==n
    assert direct(out,d,u,T)
    C['exact']+=1;C['odd_part']+=G>1;C['two_primes']+=len(primes)==2
    C['higher']+=u>1
    C['changed']+=out!=c
    C['total_terms']+=len(out)
for d in (3,5,9,15):
    for u,T in [(1,9),(1,15),(2,12)]:
        check(d,u,T)
        print('passed',d,u,T,flush=True)
check(3,1,31)
check(15,3,22)
print(dict(C))
