#!/usr/bin/env python3
"""Here: python3 -I -B -S code/tangent.py"""
from collections import Counter
from math import comb,gcd,lcm,prod
from pathlib import Path
from itertools import product
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk

def val(n,p):
    assert n
    i=0
    while n%p==0:n//=p;i+=1
    return i

def mul(a,b):
    t=Counter()
    for (i,j),u in a.items():
        for (r,s),v in b.items():
            t[i+r,j+s]+=u*v
    return {k:z for k,z in t.items() if z}

def pp(a,n):
    b={(0,0):1}
    for _ in range(n):b=mul(b,a)
    return b

def plus(a,b,f=1):
    c=Counter(a)
    c.update({k:f*z for k,z in b.items()})
    return {k:z for k,z in c.items() if z}

def jet(P,x,y,n):
    ans=[0]*(n+1)
    for (i,j),v in P.items():
        for k in range(max(0,n-i),min(n,j)+1):
            ans[k]+=v*comb(i,n-k)*comb(j,k)*x**(i-n+k)*y**(j-k)
    return ans

def shift(A,x,y,u,v):
    n=len(A)-1; out=[0]*(n+1)
    for k,z in enumerate(A):
        for i in range(n-k+1):
            for j in range(k+1):
                out[i+j]+=z*comb(n-k,i)*comb(k,j)*x**(n-k-i)*u**i*y**(k-j)*v**j
    return out

def det(M):
    a=[list(r) for r in M];n=len(a);sign=prev=1
    for j in range(n-1):
        if not a[j][j]:
            i=next((i for i in range(j+1,n) if a[i][j]),None)
            if i is None:return 0
            a[j],a[i]=a[i],a[j];sign=-sign
        y=a[j][j]
        for i in range(j+1,n):
            for k in range(j+1,n):
                z=a[i][k]*y-a[i][j]*a[j][k]
                assert z%prev==0
                a[i][k]=z//prev
        prev=y
    return sign*a[-1][-1]

def resultant(A,B):
    n=len(A)-1;r=len(B)-1
    return det([[0]*i+A+[0]*(r-1-i) for i in range(r)]+
               [[0]*i+B+[0]*(n-1-i) for i in range(n)])

def exposure(n,r,m,t):
    return r*max(m-n,0)+n*max(t-r,0)+min(n,m)*min(r,t)

def all_perms():
    # DP over selected columns for each number of rows.
    ntests=0
    for n,r in product(range(1,6),repeat=2):
        for m,t in product(range(9),repeat=2):
            costs=[(i,m,n) for i in range(r)]+[(i,t,r) for i in range(n)]
            dp={0:0}
            for j,h,w in costs:
                nd={}
                for mask,value in dp.items():
                    for i in range(w+1):
                        z=1<<(j+i)
                        if mask&z:continue
                        k=mask|z
                        nd[k]=min(nd.get(k,1000),value+max(h-i,0))
                dp=nd
            assert list(dp.values())==[exposure(n,r,m,t)]
            ntests+=1
    print("Sylvester least entry cost",ntests)

def examples():
    gen=Random(73); counter=Counter()
    for p in fk.inert_primes(7,199):
        for L in ([1,p] if p<=31 else [1]):
            x=9**L;y=25**L
            h=fk.order(9,p);g=fk.order(25,p)
            D=lcm(h,g)
            A=x**h-1;B=y**g-1
            if val(A,p)>val(B,p):x,y,A,B,h,g=y,x,B,A,g,h
            d=gcd(A,B);e=val(d,p)
            assert e>=1+(L%p==0)
            E={(h,0):1,(0,0):-1}
            F={(0,g):1,(0,0):-1}
            X={(1,0):1,(0,0):-x}
            Y={(0,1):1,(0,0):-y}
            C=plus({k:z*(B//d) for k,z in E.items()},F,-A//d)
            C2=plus(C,mul(X,E))
            u,v=jet(C,x,y,1)
            assert v%p
            Y2=plus(Y,X,int(u%p==0))
            if p<=43:
                for n in range(5):
                    for m0 in range(1,5):
                        M=[]
                        for j in range(n+1):
                            P=mul(mul(pp(X,n-j),pp(C,j)),pp(E,max(0,m0-j)))
                            assert not any(any(jet(P,x,y,k0)) for k0 in range(n))
                            M.append(jet(P,x,y,n))
                        assert val(det(M),p)==e*sum(max(0,m0-j) for j in range(n+1))
                        counter["index"]+=1
            def build(T,Z,n,m):
                return mul(mul(pp(T,min(n,m)),pp(Z,max(0,n-m))),pp(E,max(0,m-n)))
            def test(T,Z,n,m):
                P=build(T,Z,n,m)
                assert all(not any(jet(P,x,y,j)) for j in range(n))
                a=jet(P,x,y,n);assert any(a)
                k=e*(m+2)+1
                px=(pow(x,p**(k-1),p**k)-x)//p**e
                py=(pow(y,p**(k-1),p**k)-y)//p**e
                assert px%p
                assert (px*D*h*(-1) -x*D*(A//p**e))%p**e==0
                assert (py*D*g*(-1) -y*D*(B//p**e))%p**e==0
                for j,z in enumerate(shift(a,px,py,0,1)):
                    assert z%p**(e*max(m-j,0))==0
                    counter["directional"]+=1
                if L==1 and p<=31:
                    for i,j in product(range(m),repeat=2):
                        if i+j>=m:continue
                        # Fold each Taylor polynomial by the full rectangle.
                        b=Counter()
                        for (a1,a2),c in P.items():
                            b[a1%h,a2%g]+=c*comb(a1,i)*comb(a2,j)
                        assert not any(b.values())
                        counter['Hasse']+=1
                return a
            for step in range(11):
                n,r,m,t=(1+gen.randrange(4) for j in range(4))
                if step==0:n=r=m=t=1
                if step==1:n=r=4;m=t=2
                a=test(C,X,n,m)
                b=test(C2,Y2,r,t)
                y0=resultant(a,b)
                assert y0 and val(y0,p)==e*exposure(n,r,m,t)
                counter['sharp']+=1
                counter['e>1']+=int(e>1)
                counter['m<=n,t<=r']+=int(m<=n and t<=r)
                if step==0 and L==1 and p<20:print("gradient",p,h,g,u,v,y0)
    print("real lifts",dict(counter))
if __name__=="__main__":
    all_perms()
    examples()
