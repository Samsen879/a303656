"""Here: python3 -I -B -S code/dualprojection.py | cmp - code/receipts/dualprojection.txt"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm,isqrt,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rays import ds,invI,price,fk
from native import tag,fee16
from primeindex import phi
from moments import logbounds

def certify(q,r,B):
    # Evaluate a rational majorant. Both sides of the LP are checked.
    V=ds(r)
    n=len(V)
    c=[F(1,max(255,(q*d).bit_length()-1)*phi(d))/invI(d) for d in V]
    f=[e*invI(e)*B[e] for e in V]
    Z=F(0)
    T=[[F(e%d==0) for e in V]+[F(i==j) for j in range(n)]+[c[i]] for i,d in enumerate(V)]
    T.append([-b for b in f]+[Z]*(n+1))
    base=list(range(n,2*n))
    for _ in range(10000):
        k=next((i for i,x in enumerate(T[-1][:-1]) if x<0),None)
        if k is None:break
        _,_,a=min((t[-1]/t[k],base[i],i) for i,t in enumerate(T[:-1]) if t[k]>0)
        base[a]=k
        T[a]=[x/T[a][k] for x in T[a]]
        for i in range(n+1):
            if i!=a and T[i][k]:
                T[i]=[x-T[i][k]*y for x,y in zip(T[i],T[a])]
    else:raise AssertionError
    x=[Z]*(2*n)
    for i,v in enumerate(base):x[v]=T[i][-1]
    y=T[-1][n:-1]
    assert min(x+y)>=0
    w=z=Z
    for i,d in enumerate(V):
        assert sum(t for e,t in zip(V,x) if e%d==0)<=c[i]
        assert sum(t for e,t in zip(V,y) if d%e==0)>=f[i]
        w+=c[i]*y[i];z+=f[i]*x[i]
    assert w==z==T[-1][-1]
    a=[price(d)*max(B[e] for e in V if e%d==0) for d in V]
    assert all(sum(t for d,t in zip(V,a) if e%d==0)>=b for e,b in zip(V,f))
    easy=sum(u*v for u,v in zip(a,c))
    assert w<=easy<=max(B.values())*F(n,max(255,q.bit_length()-1))
    return w,easy

def test(p):
    assert fk.is_prime(p) and p%4==3
    M=p//2;h,g=fk.periods(p);n=gcd(h,g)
    A,B=sorted((M//h,M//g));C=gcd(A,B);P=A*B
    D=h*g//n;k=D//n;q,r=tag(D);T=h*g
    assert D>300001 and P**2>M and M==D*C
    G=F(fee16(D,k,D//max(h,g)),16)
    def allow(N):
        return ((F(10*C*N,21*n))**3<=F(P**2,M)
           and N<=n*G and C*N<=A*n and max(0,F(C*N,n)-2)**3<=18**3*P*C
           and max(0,N-F(T,p))**2<=p
           and ((N-1)**3<=F(52,25)**3*T or N-1<=F(4*T,p)))
    a=0;b=min(h,g)+1
    while a+1<b:
        mid=(a+b)//2
        if allow(mid):a=mid
        else:b=mid
    assert allow(a) and not allow(b)
    b=F(a,n)
    # Parity 10 and target 4. Compute the entire fibre independently by a dictionary.
    left={};v=3
    for i in range(h):
        left[v]=i;v=9*v%p
    assert v==3 and len(left)==h
    hits=[];v=1
    for j in range(g):
        u=(4-v)%p
        if u in left:hits.append((left[u],j))
        v=25*v%p
    assert v==1 and 0<len(hits)<=a and (0,0) in hits
    out={}
    for e in ds(r):
        counts=Counter((i%gcd(e,h),j%gcd(e,g)) for i,j in hits)
        v=gcd(e,n)
        w=F(v*sum(x*x for x in counts.values()),n*n)
        t=F(D,e*max(h//gcd(e,h),g//gcd(e,g)))
        assert t.denominator==1
        # Check all six bounds without rounding down the actual moment.
        assert w<=b*F(A,C) and max(0,w*C/b-2)**3<=18**3*P*C
        L=[G**2,b*F(A,C),b*t,b*v/n+F(k,e),b*b/e+F(p*v,n*n)]
        z=F(4,3)*b*v/n
        u=16*F(k*k,D)*b*v/e
        l=8*b/(3*C*e)
        assert w<=min(L) and (w<=z+l or max(0,w-z)**2<=u)
        if e==1:out[e]=b*b
        else:
            # Round ONLY the square root up. For the tested rows J1=A.
            assert max(0,A-2)**3<=18**3*P*C
            u1=F(1+isqrt((u.numerator<<192)//u.denominator),1<<96)
            assert (u1-F(1,1<<96))**2<=u<u1*u1
            out[e]=min(*L,z+max(l,u1))
        assert w<=out[e]
    u,cheap=certify(q,r,out)
    raw=max(out.values())*F(len(out),255)
    print('p,h,g,hits,cap,divs,LP and cheap per raw up x1e9',p,h,g,len(hits),a,len(out),ceil(10**9*u/raw),ceil(10**9*cheap/raw))
    return len(out)
def zero():
    num=ok=terms=0
    for p in fk.inert_primes(11,4096):
        h,g=fk.periods(p);D=lcm(h,g);q,r=tag(D)
        for u in (1,3):
            A={-u*pow(9,i,p)%p for i in range(h)}
            for v in (1,5):
                a=sum(v*pow(25,i,p)%p in A for i in range(g))
                assert a==gcd(h,g)*int(pow(u*v,D,p)==p-1)
                ok+=int(a>0);num+=1
        z,h0=certify(q,r,{e:F(1) for e in ds(r)})
        assert z==h0
        terms+=len(ds(r))
    print('all small parity cases,soluble,zero LP dimensions',num,ok,terms)
if __name__=='__main__':
    assert 6*logbounds(2)[1]+F(6,255)<F('4.2')<F('4.35')
    zero()
    print('projection checks',sum(test(p) for p in [1084103,1164811,2161279,2161927,10003951,10023511]))
    print('PASS')
